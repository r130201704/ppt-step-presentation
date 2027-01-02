# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 현장에서는 한 단계씩. 끝나고 나면 언제든 다시.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**발표 원고를 AI에 건네면 오프라인에서 열 수 있는 HTML 파일 두 개가 만들어집니다. 현장에서는 직접 진행하고, 발표 후에는 애니메이션과 자막이 자동으로 재생되는 파일을 공유하세요.**

**온라인 체험**　[발표용 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ko)　·　[자동 재생 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ko)　·　[스킬 다운로드 ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![같은 비가 내리는 두 거리를 비교하며 빗물정원이 물을 잠시 머금어 배수관의 부담을 줄이는 과정을 살펴보세요.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=ko)

*13초 미리보기 · 자동 재생 구간 1.65배속*　·　[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko)

## 도시는 내리는 비를 어떻게 받아 낼까요?

같은 비가 내리는 두 거리를 비교하며 빗물정원이 물을 잠시 머금어 배수관의 부담을 줄이는 과정을 살펴보세요.

발표할 때는 ←와 →로 한 단계씩 이동하고 Page Up과 Page Down으로 슬라이드를 넘기세요. 자동 재생용 파일에서는 재생 버튼을 한 번 누르세요. 오른쪽 위 지구본 옆에서 언어를 바꿔도 재생 위치는 유지됩니다.

예시는 슬라이드 3장, 총 10단계, 82초 분량이며 음성 해설은 없습니다. 플레이어 메뉴는 10개 언어를 지원합니다. 다국어 작품을 만들 때는 AI에 각 언어의 번역표를 스토리보드에 채워 달라고 요청하세요.

**다운로드**　[발표용](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[자동 재생](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[원본 스토리보드](examples/story.json)



## 나만의 애니메이션 만들기

**[스킬 다운로드 · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Python 3.9 이상을 설치하고 스킬 ZIP 파일을 다운로드해 압축을 풉니다. 같은 이름의 폴더가 있다면 먼저 백업하세요. 압축을 푼 스킬 폴더를 `~/.codex/skills/ppt-step-presentation` 경로에 놓고 Codex를 다시 시작하세요.

```text
$ppt-step-presentation 스킬로 손을 손전등에 가까이 대면 벽에 생긴 그림자가 왜 커지는지 초등학생에게 설명하는 애니메이션 슬라이드 두 장을 만들어 주세요. 빛의 경로, 손, 그림자에 한국어와 영어로 이름을 붙이고 자막과 발표 대본도 두 언어로 작성해 주세요. 발표용 HTML과 자동 재생용 HTML을 각각 만들고 두 파일의 동작과 언어 전환을 오프라인에서 확인해 주세요.
```

## 사용 안내

[버전 안내 v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
