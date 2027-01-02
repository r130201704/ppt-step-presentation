"""Build self-contained PPT and film HTML files from a single storyboard."""

import argparse
import base64
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import struct
import sys
import tempfile
import wave
import xml.etree.ElementTree as ET


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "player.html"
MODES = ("ppt", "film")
THEMES = ("stage", "paper", "blueprint")
ENTERS = {"fade", "rise", "slide", "zoom", "reveal", "grow", "draw", "none"}
TAGS = set("g path line rect circle ellipse polyline polygon text tspan".split())
ATTRS = set("""
    x y x1 y1 x2 y2 dx dy rotate width height rx ry cx cy r points d pathLength
    fill fill-opacity fill-rule stroke stroke-opacity stroke-width stroke-linecap
    stroke-linejoin stroke-miterlimit stroke-dasharray stroke-dashoffset opacity
    transform vector-effect paint-order shape-rendering text-rendering
    font-family font-size font-style font-weight letter-spacing word-spacing
    text-anchor dominant-baseline alignment-baseline baseline-shift textLength lengthAdjust
""".split())
COLOR = re.compile(r"(?:#[0-9a-fA-F]{3,4}|#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?|"
                   r"[A-Za-z]+|(?:rgba?|hsla?)\([0-9.,% +/\-]+\))")
TRANSFORM = re.compile(r"(?:(?:translate|scale|rotate|matrix|skewX|skewY)\([0-9eE., +\-]+\)[ ,]*)+")
PLAIN = re.compile(r"""[\w.,% '"\+\-]+""")
ESCAPE = {ord(c): "\\u%04x" % ord(c) for c in "<>&\u2028\u2029"}


def check(valid, where, message):
    if not valid:
        raise ValueError(f"{where}: {message}")


def fields(item, where, required, optional=""):
    check(isinstance(item, dict), where, "需要 JSON 对象")
    missing = set(required.split()) - item.keys()
    extra = item.keys() - set((required + " " + optional).split())
    check(not missing, where, "缺少字段 " + ", ".join(sorted(missing)))
    check(not extra, where, "未知字段 " + ", ".join(sorted(extra)))


def strings(item, where, required, optional=""):
    for key in required.split() + optional.split():
        value = item.setdefault(key, "")
        check(isinstance(value, str) and (value.strip() or key in optional.split()),
              f"{where}.{key}", "需要文本，必填文本不可为空")


def items(value, where):
    check(isinstance(value, list) and value, where, "需要非空数组")
    for i, item in enumerate(value):
        yield item, f"{where}[{i}]"


def number(value, where, *, positive=False):
    check(type(value) in (float, int) and abs(value) <= sys.float_info.max
          and (not positive or value > 0),
          where, "需要有限正数" if positive else "需要有限数字")
    return value


def safe_svg(fragment, where):
    # Re-serialize parsed nodes. Never pass unparsed markup or namespace declarations through.
    check(isinstance(fragment, str) and not re.search(r"<!|<\?|\sxmlns\s*[:=]", fragment),
          where, "SVG 不允许声明、命名空间或实体定义")
    try:
        root = ET.fromstring(f"<g>{fragment}</g>")
    except ET.ParseError as exc:
        raise ValueError(f"{where}: SVG XML 语法错误 ({exc})") from exc
    check(any(node.tag not in ("g", "tspan") for node in root.iter()), where, "缺少 SVG 图形")
    for node in root.iter():
        check(node.tag in TAGS, where, f"不允许 SVG 元素 {node.tag}")
        text = node.tag in ("text", "tspan")
        check(text or not (node.text or "").strip(), where, "文字应放入 text 元素")
        for child in node:
            check((node.tag == "g" and child.tag != "tspan") or (text and child.tag == "tspan"),
                  where, f"{node.tag} 内不允许 {child.tag}")
            check(text or not (child.tail or "").strip(), where, "文字应放入 text 元素")
        for key, value in node.attrib.items():
            if key == "data-fit" and node.tag == "text":
                check(re.fullmatch(r"[1-9][0-9]{0,3}", value) and int(value) <= 1280,
                      where, "data-fit 只能是 1 至 1280 的整数")
                continue
            check(key in ATTRS, where, f"不允许 SVG 属性 {key}")
            rule = {"fill": COLOR, "stroke": COLOR, "transform": TRANSFORM}.get(key, PLAIN)
            check(rule.fullmatch(value.strip()), where, f"不允许的 SVG 属性值 {key}")
    return "".join(ET.tostring(child, encoding="unicode") for child in root)


def local_file(root, name, where):
    check(isinstance(name, str) and name.strip(), where, "需要相对文件路径")
    path = Path(name.replace("\\", "/"))
    check(not path.anchor and ":" not in name and ".." not in path.parts and "\0" not in name,
          where, "仅允许分镜所在目录内的相对路径")
    try:
        source = (root / path).resolve(strict=True)
        check(source.is_relative_to(root) and source.is_file(), where, "文件必须在分镜目录树内")
        return source.suffix.lower(), source.read_bytes()
    except (OSError, RuntimeError) as exc:
        raise ValueError(f"{where}: 无法读取 {name} ({exc})") from exc


def uri(mime, data):
    return f"data:{mime};base64," + base64.b64encode(data).decode("ascii")


def image(root, name, where):
    ext, data = local_file(root, name, where)
    if ext == ".png" and data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"):
        return uri("image/png", data)
    if ext in (".jpg", ".jpeg") and data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9"):
        return uri("image/jpeg", data)
    if (ext == ".webp" and data[:4] == b"RIFF" and data[8:12] == b"WEBP"
            and data[12:16] in (b"VP8 ", b"VP8L", b"VP8X")):
        return uri("image/webp", data)
    raise ValueError(f"{where}: 需要扩展名与文件签名一致的 PNG、JPEG 或 WebP 图片")


def audio(root, name, where):
    ext, data = local_file(root, name, where)
    check(ext == ".wav" and data[:4] == b"RIFF" and data[8:12] == b"WAVE"
          and int.from_bytes(data[4:8], "little") + 8 <= len(data),
          where, "需要本地 PCM WAV")
    try:
        with wave.open(io.BytesIO(data), "rb") as wav:
            frames, rate = wav.getnframes(), wav.getframerate()
            size = frames * wav.getnchannels() * wav.getsampwidth()
            check(wav.getcomptype() == "NONE" and frames > 0 and rate > 0
                  and len(wav.readframes(frames)) == size, where, "PCM WAV 为空或数据不完整")
    except (wave.Error, EOFError, struct.error, OSError, RuntimeError) as exc:
        raise ValueError(f"{where}: 无法读取 PCM WAV ({exc})") from exc
    return uri("audio/wav", data), frames / rate


def timing(item, where, limit, key):
    delay = number(item.setdefault("delay", 0), where + ".delay")
    check(0 <= delay <= limit, where + ".delay", "延迟须在图层开始步骤的时长内")
    length = number(item.setdefault(key, min(0.7, limit - delay)), where + "." + key)
    end = delay + length
    check(length >= 0 and (key != "seconds" or length > 0)
          and (end <= limit or math.isclose(end, limit, rel_tol=1e-15)),
          where, f"请检查 delay 和 {key}，本步时长为 {limit} 秒")


LOCALES = ("zh-CN", "en", "zh-TW", "ja", "ko", "es", "fr", "de", "pt-BR", "ru")


def story_strings(story):
    """Collect text runs only. Timing, identifiers, and geometry are never translated."""
    yield story["title"]
    yield story["subtitle"]
    for page in story["pages"]:
        yield page["title"]
        yield page["chapter"]
        for step in page["steps"]:
            yield from (step[key] for key in ("label", "caption", "notes"))
        for layer in page["layers"]:
            yield layer["alt"]
            if "svg" in layer:
                for node in ET.fromstring("<g>" + layer["svg"] + "</g>").iter("text"):
                    yield from node.itertext()


def validate_languages(story):
    default = story.setdefault("locale", "zh-CN")
    check(default in LOCALES, "locale", "支持 " + ", ".join(LOCALES))
    translations = story.setdefault("translations", {})
    check(isinstance(translations, dict), "translations", "需要按语言代码分组的翻译表")
    keys = {s.strip() for s in story_strings(story) if s.strip()}
    for code, text in translations.items():
        where = "translations." + code
        check(code in LOCALES and code != default, where, "不支持的语言代码或与原文语言重复")
        check(isinstance(text, dict), where, "需要原文与译文的键值对")
        missing = keys - text.keys()
        extra = text.keys() - keys
        if missing:
            raise ValueError(f"{where}: 缺少 {len(missing)} 条译文，例如 {min(missing)!r}")
        if extra:
            raise ValueError(f"{where}: 多出 {len(extra)} 条译文，例如 {min(extra)!r}")
        for key, value in text.items():
            check(isinstance(value, str) and value.strip(), where, f"译文为空或类型错误 {key!r}")


def normalize(story, root):
    fields(story, "story", "title pages", "subtitle locale translations theme")
    check(story.setdefault("theme", "stage") in THEMES, "theme", "支持 " + ", ".join(THEMES))
    strings(story, "story", "title", "subtitle")
    for page, p in items(story["pages"], "pages"):
        fields(page, p, "title steps layers", "chapter")
        strings(page, p, "title", "chapter")
        steps = page["steps"]
        for step, s in items(steps, p + ".steps"):
            fields(step, s, "label caption", "notes seconds audio")
            strings(step, s, "label caption", "notes")
            number(step.setdefault("seconds", 6), s + ".seconds", positive=True)
            if "audio" in step:
                step["audio"], step["seconds"] = audio(root, step["audio"], s + ".audio")

        visible, changed = set(), set()
        for layer, l in items(page["layers"], p + ".layers"):
            fields(layer, l, "from alt", "to svg src x y width height enter delay duration motion")
            strings(layer, l, "alt")
            first, last = layer["from"], layer.setdefault("to", len(steps))
            check(type(first) is int and type(last) is int and 1 <= first <= last <= len(steps),
                  l, f"from/to 须为 1 至 {len(steps)} 之间的整数，且 from ≤ to")
            visible.update(range(first, last + 1))
            changed.update((first, last + 1))
            check(("svg" in layer) != ("src" in layer), l, "必须且只能提供 svg 或 src 之一")
            if "svg" in layer:
                layer["svg"] = safe_svg(layer["svg"], l + ".svg")
            else:
                layer["src"] = image(root, layer["src"], l + ".src")
            for key, default in (("x", 0), ("y", 0), ("width", 1280), ("height", 480)):
                number(layer.setdefault(key, default), l + "." + key, positive=key in ("width", "height"))
            enter = layer.setdefault("enter", "fade")
            check(isinstance(enter, str) and enter in ENTERS, l + ".enter", "不支持此入场方式")
            limit = steps[first - 1]["seconds"]
            timing(layer, l, limit, "duration")
            if "motion" in layer:
                motion = layer["motion"]
                fields(motion, l + ".motion", "dx dy seconds", "delay scale")
                for key in ("dx", "dy"):
                    number(motion[key], l + ".motion." + key)
                number(motion.setdefault("scale", 1), l + ".motion.scale", positive=True)
                timing(motion, l + ".motion", limit, "seconds")
        for i in range(1, len(steps) + 1):
            check(i in visible, f"{p} 第 {i} 步", "缺少可见图层")
            check(i in changed, f"{p} 第 {i} 步", "需新增或移除至少一个图层")
    validate_languages(story)
    return story


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, "JSON", f"重复字段 {key}")
        result[key] = value
    return result


def install_new(staged, path):
    """Publish without clobbering a file that appeared during rendering."""
    if os.name == "nt":
        os.rename(staged, path)  # On Windows rename always refuses an existing file.
        return
    try:
        os.link(staged, path)
    except FileExistsError:
        raise
    except (OSError, NotImplementedError):
        # FAT and some network shares lack hard links. Reserve the name exclusively.
        path.touch(exist_ok=False)
        try:
            os.replace(staged, path)
        except BaseException:
            path.unlink()
            raise


def publish(out, files, force):
    check(not out.is_symlink(), out, "输出目录不可为符号链接")
    out.mkdir(parents=True, exist_ok=True)
    targets = [out / name for name in files]
    for path in targets:
        check(not path.is_symlink(), path, "目标不可为符号链接")
        check(not path.exists() or path.is_file(), path, "目标不是普通文件")
        check(force or not path.exists(), path, "已存在，请更换名称或指定 --force")

    # Stage on the destination volume. An individual rename is atomic. If a later
    # rename fails, restore earlier files and retain backups if recovery fails.
    stage = Path(tempfile.mkdtemp(dir=out, prefix=".deck-"))
    backups, installed = {}, []
    cleanup = True
    try:
        for path in targets:
            (stage / path.name).write_bytes(files[path.name].encode("utf-8"))
            if force and path.exists():
                backups[path] = stage / (path.name + ".bak")
                shutil.copy2(path, backups[path])
        for path in targets:
            if path in backups:
                os.replace(stage / path.name, path)
            else:
                install_new(stage / path.name, path)
            installed.append(path)
    except BaseException:
        try:
            for path in reversed(installed):
                if path in backups:
                    os.replace(backups[path], path)
                else:
                    path.unlink()
        except OSError as exc:
            cleanup = False
            raise OSError(f"回滚失败，请检查暂存目录 {stage} ({exc})") from exc
        raise
    finally:
        if cleanup:
            shutil.rmtree(stage)
    return targets


def build(source, out, name="deck", force=False, theme=None):
    check(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}", name)
          and not re.fullmatch(r"CON|PRN|AUX|NUL|(?:COM|LPT)\d", name.upper()),
          "--name", "请用 1 至 64 位英文字母、数字、下划线或短横线，首位为字母或数字，避开设备名")
    source = source.resolve(strict=True)
    raw = json.loads(source.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    story = normalize(raw, source.parent)
    if theme is not None:
        check(theme in THEMES, "--theme", "支持 " + ", ".join(THEMES))
        story["theme"] = theme
    payload = json.dumps(story, ensure_ascii=False, allow_nan=False, separators=(",", ":")).translate(ESCAPE)
    template = TEMPLATE.read_text(encoding="utf-8")
    check(template.count("@@MODE@@") == template.count("@@STORY@@") == 1,
          TEMPLATE, "模板必须各含一个 @@MODE@@ 和 @@STORY@@")
    files = {}
    for mode in MODES:
        values = {"@@MODE@@": mode, "@@STORY@@": payload}
        files[f"{name}.{mode}.html"] = re.sub(r"@@(?:MODE|STORY)@@", lambda m: values[m[0]], template)
    return publish(out, files, force)


def main():
    parser = argparse.ArgumentParser(description="根据一份分镜构建 PPT 和影片两份离线 HTML")
    parser.add_argument("story", type=Path, help="UTF-8 JSON 分镜")
    parser.add_argument("--out", type=Path, default=Path("dist"), help="输出目录，默认 dist")
    parser.add_argument("--name", default="deck", help="文件名前缀，默认 deck")
    parser.add_argument("--theme", choices=THEMES, help="本次主题，覆盖分镜设置，保留原稿")
    parser.add_argument("--force", action="store_true", help="允许覆盖已有文件")
    parser.add_argument("--strings", action="store_true", help="只向标准输出写翻译表，供 AI 补全")
    args = parser.parse_args()
    try:
        if args.strings:
            raw = json.loads(args.story.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
            if isinstance(raw, dict):
                raw.pop("translations", None)
            normalized = normalize(raw, args.story.resolve().parent)
            table = dict.fromkeys((s.strip() for s in story_strings(normalized) if s.strip()), "")
            print(json.dumps(table, ensure_ascii=False, indent=2))
            return
        for path in build(args.story, args.out, args.name, args.force, args.theme):
            print(path)
    except (OSError, ValueError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
