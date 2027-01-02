"""Run from the skill directory with python -B -m unittest discover -s tests."""

import base64
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import wave


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build.py"
spec = importlib.util.spec_from_file_location("builder", SCRIPT)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
EXAMPLE = SCRIPT.parents[1] / "examples" / "story.json"
PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGNgYGAAAAAEAAH2FzhVAAAAAElFTkSuQmCC"
WEBP = "UklGRhoAAABXRUJQVlA4TA4AAAAvAAAAAAcQEf0PRET/Aw=="
JPEG = (
    "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcGBQgHBwcJCQgKDBQNDAsLDBkSEw8UHRofHh0aHBwgJC4nICIsIxwc"
    "KDcpLDAxNDQ0Hyc5PTgyPC4zNDL/2wBDAQkJCQwLDBgNDRgyIRwhMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIy"
    "MjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjIyMjL/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAj/"
    "xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFAEBAAAAAAAAAAAAAAAAAAAAAP/EABQRAQAAAAAAAAAAAAAAAAAAAAD/2gAMAwEAAhEDEQA/AJ/AB//Z"
)


def payload(path):
    text = path.read_text(encoding="utf-8")
    return text.split('type="application/json">', 1)[1].split("</script>", 1)[0]


class BuildTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "dist"
        self.source = self.root / "examples" / "story.json"
        self.source.parent.mkdir()
        self.step = {"label": "Start", "caption": "第一步"}
        self.layer = {"from": 1, "alt": "圆", "svg": '<circle cx="50" cy="20" r="10"/>'}
        self.page = {"title": "一", "steps": [self.step], "layers": [self.layer]}
        self.story = {"title": "中文 demo", "pages": [self.page]}

    def build(self, **kwargs):
        self.source.write_text(json.dumps(self.story, ensure_ascii=False), encoding="utf-8")
        return builder.build(self.source, self.out, **kwargs)

    def test_theme_default_and_valid_story_values(self):
        for theme in (None, *builder.THEMES):
            if theme:
                self.story["theme"] = theme
            for path in self.build(force=True):
                data = json.loads(payload(path))
                self.assertEqual(data["theme"], theme or "stage")

    def test_invalid_theme_is_rejected_before_writing(self):
        for invalid in ("", None, [], {}, False, "Stage", "custom"):
            self.story["theme"] = invalid
            with self.assertRaisesRegex(ValueError, "theme"):
                self.build()
        self.assertFalse(self.out.exists())

    def test_cli_theme_override_preserves_source(self):
        self.story["theme"] = "paper"
        self.source.write_text(json.dumps(self.story), encoding="utf-8")
        cmd = [sys.executable, "-X", "utf8", str(SCRIPT), str(self.source),
               "--out", str(self.out), "--theme"]
        subprocess.run(cmd + ["blueprint"], capture_output=True, check=True)
        for mode in builder.MODES:
            data = json.loads(payload(self.out / f"deck.{mode}.html"))
            self.assertEqual(data["theme"], "blueprint")
        self.assertEqual(json.loads(self.source.read_text(encoding="utf-8")), self.story)
        self.assertNotEqual(subprocess.run(cmd + ["invalid"], capture_output=True).returncode, 0)

    def test_template_sources_rebuild_in_each_theme(self):
        for name in ("story", "cat", "coffee"):
            source = EXAMPLE.with_name(name + ".json")
            for theme in builder.THEMES:
                pair = builder.build(source, self.out, name, force=True, theme=theme)
                self.assertEqual(len(pair), 2)
                for path in pair:
                    data = json.loads(payload(path))
                    self.assertEqual(data["theme"], theme)
                    self.assertGreaterEqual(len(data["pages"]), 2)
                    self.assertEqual(len(data["translations"]), 9)

    def test_cli_pair_and_force(self):
        self.source.write_text(json.dumps(self.story), encoding="utf-8")
        cmd = [sys.executable, "-X", "utf8", str(SCRIPT), "examples/story.json",
               "--out", "dist", "--name", "demo"]

        def run(*args):
            return subprocess.run(cmd + list(args), cwd=self.root, capture_output=True, encoding="utf-8")

        first = run()
        self.assertEqual(first.returncode, 0, first.stderr)
        ppt, film = (self.out / f"demo.{mode}.html" for mode in ("ppt", "film"))
        self.assertIn('data-mode="ppt"', ppt.read_text(encoding="utf-8"))
        self.assertIn('data-mode="film"', film.read_text(encoding="utf-8"))
        self.assertEqual(payload(ppt), payload(film))
        ppt.write_bytes(b"prior")
        denied = run()
        self.assertNotEqual(denied.returncode, 0)
        self.assertIn("--force", denied.stderr)
        self.assertEqual(ppt.read_bytes(), b"prior")
        self.assertEqual(run("--force").returncode, 0)
        self.assertEqual(payload(ppt), payload(film))

    @unittest.skipUnless(EXAMPLE.is_file(), "Sample storyboard not installed")
    def test_shipped_example(self):
        ppt, film = builder.build(EXAMPLE, self.out)
        original = json.loads(EXAMPLE.read_text(encoding="utf-8-sig"))
        story = json.loads(payload(ppt))
        self.assertEqual(story["title"], original["title"])
        self.assertEqual(len(story["pages"]), len(original["pages"]))
        self.assertEqual(payload(ppt), payload(film))
        for path, mode in ((ppt, "ppt"), (film, "film")):
            html = path.read_text(encoding="utf-8")
            self.assertIn(f'data-mode="{mode}"', html)
            self.assertNotIn("@@STORY@@", html)
            self.assertNotIn("@@MODE@@", html)
            self.assertNotRegex(html, r"""<(?:script|img|audio)\b[^>]*\bsrc=['"]https?://""")

    def test_defaults_and_json_injection(self):
        self.story["title"] = "</script><img onerror=alert(1)>&\u2028\u2029@@MODE@@@@STORY@@"
        self.layer["motion"] = {"dx": 3, "dy": -8, "seconds": 4}
        ppt, film = self.build()
        self.assertEqual([ppt.name, film.name], ["deck.ppt.html", "deck.film.html"])
        raw = payload(film)
        self.assertFalse(set("<>&\u2028\u2029").intersection(raw))
        self.assertEqual(payload(ppt), raw)
        story = json.loads(raw)
        self.assertEqual(story["title"], self.story["title"])
        # Old storyboards omit both language fields and still build the same pair.
        self.assertEqual((story["locale"], story["translations"]), ("zh-CN", {}))
        page = story["pages"][0]
        self.assertEqual((story["subtitle"], page["chapter"]), ("", ""))
        self.assertEqual(page["steps"][0], dict(self.step, seconds=6, notes=""))
        layer = page["layers"][0]
        self.assertEqual([layer[k] for k in ("to", "x", "y", "width", "height", "enter", "delay", "duration")],
                         [1, 0, 0, 1280, 480, "fade", 0, 0.7])
        self.assertEqual(layer["motion"]["delay"], 0)
        self.assertEqual(layer["motion"]["scale"], 1)

    def test_cli_strings(self):
        self.story.update(subtitle=" 副标题 ", translations={"en": {"旧标题": "Old title"}})
        self.page["chapter"] = "章节"
        self.step["notes"] = "讲稿"
        self.layer["svg"] = (
            '<text x="8" data-fit="210"> A &amp; B <tspan dy="5"> 标签 </tspan>尾文</text>'
            '<text>标签</text><text>  </text>'
        )
        (self.source.parent / "pixel.png").write_bytes(base64.b64decode(PNG))
        self.page["layers"].append({"from": 1, "alt": "图片", "src": "pixel.png"})
        self.source.write_text(json.dumps(self.story, ensure_ascii=False), encoding="utf-8-sig")
        before = self.source.read_bytes()
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT), "examples/story.json", "--strings"],
            cwd=self.root, capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = ["中文 demo", "副标题", "一", "章节", "Start", "第一步", "讲稿",
                    "圆", "A & B", "标签", "尾文", "图片"]
        table = json.loads(result.stdout, object_pairs_hook=builder.unique_keys)
        self.assertEqual(list(table), expected)
        self.assertEqual(table, dict.fromkeys(expected, ""))
        self.assertEqual(self.source.read_bytes(), before)
        self.assertFalse(self.out.exists())

    def test_translations_round_trip_and_script_escaping(self):
        self.story.update(locale="en", title="Rain")
        self.page["title"] = "Street"
        self.step["caption"] = "First step"
        self.layer.update(alt="Sign", svg='<text data-fit="140">Water</text>')
        unsafe = '</script><img onerror=alert(1)>&\u2028\u2029@@MODE@@@@STORY@@'
        self.story["translations"] = {
            "zh-CN": {"Rain": "雨", "Street": "街道", "Start": "开始", "First step": "第一步",
                      "Sign": "标志", "Water": unsafe},
            "pt-BR": {"Rain": "Chuva", "Street": "Rua", "Start": "Início", "First step": "Primeiro passo",
                      "Sign": "Placa", "Water": "Água"},
        }
        ppt, film = self.build()
        raw = payload(ppt)
        self.assertEqual(raw, payload(film))
        self.assertFalse(set("<>&\u2028\u2029").intersection(raw))
        story = json.loads(raw)
        self.assertEqual(story["locale"], "en")
        self.assertEqual(story["translations"], self.story["translations"])
        page = story["pages"][0]
        self.assertEqual(page["layers"][0]["svg"], self.layer["svg"])
        self.assertEqual(page["steps"][0]["caption"], "First step")

    def test_invalid_translations(self):
        self.layer["svg"] = "<text>半径</text>"
        valid = {"中文 demo": "Demo", "一": "One", "Start": "Start", "第一步": "First step",
                 "圆": "Circle", "半径": "Radius"}
        for patch, error in [
            ({"locale": "unknown"}, "locale"),
            ({"translations": []}, "translations"),
            ({"translations": {"unknown": valid}}, r"translations\.unknown"),
            ({"locale": "en", "translations": {"en": valid}}, r"translations\.en"),
            ({"translations": {"en": []}}, r"translations\.en"),
            ({"translations": {"en": {k: v for k, v in valid.items() if k != "半径"}}}, "缺少.*半径"),
            ({"translations": {"en": dict(valid, stale="Old")}}, "多出.*stale"),
        ]:
            with self.subTest(patch=patch), mock.patch.dict(self.story, patch):
                with self.assertRaisesRegex(ValueError, error):
                    self.build()
        for bad in ("", " \t", None, 3, False, ["Radius"], {}):
            self.story["translations"] = {"en": valid, "de": {**valid, "半径": bad}}
            with self.subTest(value=bad), self.assertRaisesRegex(ValueError, r"translations\.de.*半径"):
                self.build()
        self.assertFalse(self.out.exists())

    def test_svg_data_fit(self):
        self.layer["svg"] = '<text data-fit="1">A</text><text data-fit="1280">B</text>'
        for path in self.build():
            svg = json.loads(payload(path))["pages"][0]["layers"][0]["svg"]
            self.assertEqual(svg, self.layer["svg"])
        for value in ("", "0", "-1", "01", "1.5", "1e2", " 10", "20px", "1281", "10000"):
            with self.subTest(width=value), self.assertRaisesRegex(ValueError, "data-fit"):
                self.layer["svg"] = f'<text data-fit="{value}">A</text>'
                self.build(force=True)
        for svg in ('<rect data-fit="20"/>', '<text><tspan data-fit="20">A</tspan></text>'):
            with self.subTest(svg=svg), self.assertRaisesRegex(ValueError, "data-fit"):
                self.layer["svg"] = svg
                self.build(force=True)

    def test_motion_scale(self):
        self.layer["motion"] = {"dx": 60, "dy": -10, "seconds": 2, "scale": 1.5}
        for path in self.build():
            layer = json.loads(payload(path))["pages"][0]["layers"][0]
            self.assertEqual(layer["motion"]["scale"], 1.5)
        for scale in (0, -1, True, "1.5", float("inf")):
            with self.subTest(scale=scale), self.assertRaisesRegex(ValueError, r"motion\.scale"):
                self.layer["motion"]["scale"] = scale
                self.build(force=True)

    def test_media_embed_and_timing(self):
        folder = self.source.parent / "media"
        folder.mkdir()
        audio = folder / "voice.wav"
        with wave.open(str(audio), "wb") as stream:
            stream.setparams((1, 2, 8000, 0, "NONE", ""))
            stream.writeframes(b"\0\0" * 4000)
        self.step.update(seconds=10, audio="media/voice.wav")
        self.layer.pop("svg")
        self.layer.update(delay=0.2)
        for ext, mime, data in [("png", "png", PNG), ("jpg", "jpeg", JPEG), ("webp", "webp", WEBP)]:
            with self.subTest(ext=ext):
                (folder / f"pixel.{ext}").write_bytes(base64.b64decode(data))
                self.layer["src"] = f"media/pixel.{ext}"
                page = json.loads(payload(self.build(force=True)[0]))["pages"][0]
                step, layer = page["steps"][0], page["layers"][0]
                self.assertEqual(layer["src"], f"data:image/{mime};base64,{data}")
                self.assertEqual(base64.b64decode(step["audio"].split(",")[1]), audio.read_bytes())
                self.assertEqual(step["seconds"], 0.5)
                self.assertAlmostEqual(layer["duration"], 0.3)
        self.layer["duration"] = 0.4
        with self.assertRaisesRegex(ValueError, "duration"):
            self.build(force=True)
        audio.write_bytes(audio.read_bytes()[:-2])
        with self.assertRaisesRegex(ValueError, "WAV"):
            self.build(force=True)

    def test_invalid_audio(self):
        self.step["audio"] = "voice.wav"
        audio = self.source.parent / self.step["audio"]
        with wave.open(str(audio), "wb") as stream:
            stream.setparams((1, 2, 8000, 0, "NONE", ""))
            stream.writeframes(b"\x00\x00")
        data = audio.read_bytes()
        for bad in (b"fake", data[:20] + b"\x06\x00" + data[22:], data[:24] + bytes(4) + data[28:]):
            with self.subTest(header=bad[:28]), self.assertRaisesRegex(ValueError, "WAV"):
                audio.write_bytes(bad)
                self.build()
        self.assertFalse(self.out.exists())

    def test_svg(self):
        self.layer["svg"] = (
            '<g transform="translate(-1,2) scale(2)" opacity=".7"><path d="M0 0 L2 2" fill="none" '
            'stroke="#123abc" stroke-dasharray="1 3" stroke-linecap="round" stroke-linejoin="round"/>'
            '<text text-anchor="middle">A &amp; B<tspan dy="6">文字</tspan></text></g><rect x="4"/>'
        )
        self.build()
        for bad in [
            '<!DOCTYPE g [<!ENTITY z SYSTEM "file:///test">]><text>&z;</text>',
            '<?xml-stylesheet href="a.css"?>', '<g xmlns="urn:x"><path/></g>', '<image href="a"/>',
            '<script>alert(0)</script>', '<foreignObject/>', '<text onclick="x()"/>',
            '<path style="fill: red"/>', '<path fill="url(#a)"/>', '<rect stroke="u&#114;l(x)"/>',
            r'<rect fill="u\72l(x)"/>', '<path transform="url(x)"/>', '<path d="url(x)"/>',
            '<rect href="https://example.invalid"/>', '<text></text></svg>', '<g/>',
        ]:
            with self.subTest(svg=bad), self.assertRaisesRegex(ValueError, "svg"):
                self.layer["svg"] = bad
                self.build(force=True)

    def test_visibility_and_changes(self):
        self.page["steps"].append(dict(self.step))
        with self.assertRaisesRegex(ValueError, "第 2 步"):
            self.build()
        self.layer["to"] = 1
        with self.assertRaisesRegex(ValueError, "第 2 步"):
            self.build()
        self.page["layers"].append(dict(self.layer, to=2))
        self.build()  # A removal alone is a valid change.

    def test_bad_fields_and_timing(self):
        for patch in [
            {"from": True}, {"from": 0}, {"to": 2}, {"to": 1.0}, {"enter": "blink"},
            {"alt": " "}, {"width": -5}, {"x": float("inf")}, {"delay": -1},
            {"delay": 5.9, "duration": 0.2}, {"motion": {"dx": 0, "dy": 1, "seconds": 6.1}},
            {"motion": {"dx": 2, "seconds": 3}}, {"src": "x.png"}, {"unknown": 1},
        ]:
            with self.subTest(patch=patch), self.assertRaisesRegex(ValueError, "layers"):
                self.page["layers"] = [dict(self.layer, **patch)]
                self.build()
        self.assertFalse(self.out.exists())

    def test_invalid_steps(self):
        for seconds in (False, 0, -2, None, "3", float("nan"), float("inf"), 10**400):
            with self.subTest(seconds=seconds), self.assertRaisesRegex(ValueError, "seconds"):
                self.step["seconds"] = seconds
                self.build()
        self.step["seconds"] = 0.3
        self.layer.update(delay=0.1, duration=0.2)
        self.build()  # 0.1 + 0.2 should fit within 0.3 s, allowing for float rounding.

    def test_path_and_format_checks(self):
        for name in ("../demo", "a.b", "a/b", r"a\b", "-x", "NUL", "COM1", "a" * 65, ""):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "--name"):
                self.build(name=name)
        (self.root / "outside.png").write_bytes(base64.b64decode(PNG))
        (self.source.parent / "fake.png").write_bytes(b"<svg/>")
        self.layer.pop("svg")
        for name in ("../outside.png", "https://example.invalid/a", "fake.png", "absent.jpg",
                     "/root/a.png", r"C:\x.png", r"\\host\img", "data:image/png;base64," + PNG):
            with self.subTest(src=name), self.assertRaisesRegex(ValueError, "src"):
                self.layer["src"] = name
                self.build()

    def test_symlink_guards(self):
        outside = self.root / "outside.png"
        outside.write_bytes(base64.b64decode(PNG))
        try:
            (self.source.parent / "link.png").symlink_to(outside)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"Symlink creation unavailable: {exc}")
        ppt, film = self.build()
        film.unlink()
        film.symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "film"):
            self.build(force=True)
        self.assertEqual(outside.read_bytes(), base64.b64decode(PNG))
        self.layer.pop("svg")
        self.layer["src"] = "link.png"
        with self.assertRaisesRegex(ValueError, "src"):
            self.build(force=True)

    def test_pair_rollback(self):
        ppt, film = self.build()
        original = [p.read_bytes() for p in (ppt, film)]
        self.story["title"] = "replacement"
        replace = os.replace

        def fail_second(src, dst):
            if dst == film:
                self.assertNotEqual(ppt.read_bytes(), original[0])
                raise PermissionError("film is open")
            replace(src, dst)

        with mock.patch.object(builder.os, "replace", side_effect=fail_second):
            with self.assertRaises(PermissionError):
                self.build(force=True)
            self.assertEqual([ppt.read_bytes(), film.read_bytes()], original)
            ppt.unlink()
            with self.assertRaises(ValueError):
                self.build()
            self.assertFalse(ppt.exists())
            with self.assertRaises(PermissionError):
                self.build(force=True)
            self.assertEqual(list(self.out.iterdir()), [film])
            self.assertEqual(film.read_bytes(), original[1])

    def test_without_hard_links(self):
        with mock.patch.object(builder.os, "link", side_effect=OSError("links unavailable")):
            ppt, film = self.build()
            self.assertEqual(payload(ppt), payload(film))
            staged = self.root / "new.html"
            staged.write_bytes(b"concurrent generation")
            with self.assertRaises(FileExistsError):
                builder.install_new(staged, ppt)
            self.assertEqual(payload(ppt), payload(film))

    def test_failed_first_publish(self):
        install_new = builder.install_new

        def fail_second(staged, path):
            if path.name == "deck.film.html":
                raise OSError("second file unavailable")
            install_new(staged, path)

        with mock.patch.object(builder, "install_new", side_effect=fail_second):
            with self.assertRaisesRegex(OSError, "second file"):
                self.build()
        self.assertEqual(list(self.out.iterdir()), [])

    def test_template_and_duplicate_keys(self):
        template = self.root / "bad.html"
        template.write_text("@@MODE@@@@STORY@@@@STORY@@", encoding="utf-8")
        with mock.patch.object(builder, "TEMPLATE", template), self.assertRaisesRegex(ValueError, "@@STORY@@"):
            self.build()
        self.source.write_text('{"title":"a","title":"b"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "title"):
            builder.build(self.source, self.out)
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
