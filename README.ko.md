# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 현장에서는 한 단계씩. 끝나고 나면 언제든 다시.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**발표 원고를 AI에 건네면 오프라인에서 열 수 있는 HTML 파일 두 개가 만들어집니다. 현장에서는 직접 진행하고, 발표 후에는 애니메이션과 자막이 자동으로 재생되는 파일을 공유하세요.**

**온라인 체험**　[발표용 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ko)　·　[자동 재생 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ko)　·　[스킬 다운로드 ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![같은 비가 내리는 두 거리를 비교하며 빗물정원이 물을 잠시 머금어 배수관의 부담을 줄이는 과정을 살펴보세요.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=ko)

*13초 미리보기 · 자동 재생 구간 1.65배속*　·　[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko)

## 도시는 내리는 비를 어떻게 받아 낼까요?

같은 비가 내리는 두 거리를 비교하며 빗물정원이 물을 잠시 머금어 배수관의 부담을 줄이는 과정을 살펴보세요.

발표할 때는 ←와 →로 한 단계씩 이동하고 Page Up과 Page Down으로 슬라이드를 넘기세요. 자동 재생용 파일에서는 재생 버튼을 한 번 누르세요. 오른쪽 위 지구본 옆에서 언어를 바꿔도 재생 위치는 유지됩니다.

예시는 슬라이드 3장, 총 10단계, 82초 분량이며 음성 해설은 없습니다. 플레이어 메뉴는 10개 언어를 지원합니다. 다국어 작품을 만들 때는 AI에 각 언어의 번역표를 스토리보드에 채워 달라고 요청하세요.

**다운로드**　[발표용](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[자동 재생](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[원본 스토리보드](examples/story.json)

## [프롬프트 작업실 ↗](https://r130201704.github.io/ppt-step-presentation/?lang=ko#studio)

이 페이지에서는 프롬프트만 생성합니다. 다운로드 파일은 선택한 테마를 적용한 예시 스토리보드입니다. 스킬이 설치된 Codex에 프롬프트를 붙여 넣으세요. AI가 장면과 번역을 새로 작성하고 HTML 두 파일을 만든 뒤 오프라인에서 확인합니다.

- **[나란히 비교](https://r130201704.github.io/ppt-step-presentation/?lang=ko&layout=compare&theme=stage#studio)** · [도시는 내리는 비를 어떻게 받아 낼까요?](examples/story.json)　같은 비가 내리는 두 거리를 비교하듯 양쪽을 같은 상태에서 시작해 조건 하나를 바꾸고 결과가 어떻게 달라지는지 나란히 보여 주세요.
- **[단계별 설명](https://r130201704.github.io/ppt-step-presentation/?lang=ko&layout=explain&theme=paper#studio)** · [신경망은 어떻게 고양이를 알아볼까요?](examples/cat.json)　픽셀에서 고양이를 알아보기까지의 과정처럼 한 단계에 한 가지 핵심 변화와 그 이유를 설명하고 결과를 다음 단계에 연결하세요.
- **[과정 따라가기](https://r130201704.github.io/ppt-step-presentation/?lang=ko&layout=journey&theme=blueprint#studio)** · [커피 한 잔의 세계 여행](examples/coffee.json)　같은 원두가 농장에서 커피 한 잔이 되기까지의 여정처럼 하나의 대상을 따라가며 각 지점의 동작과 변화를 보여 주세요.

화면 테마　현장 상영 `stage`　·　인쇄용 자료 `paper`　·　기술 도면 `blueprint`

각색할 때는 설명 목표, 레이어, 자막, 발표 대본과 번역문 전체를 함께 수정하세요.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## 사례 갤러리

프롬프트로 내용을 바꾸거나 원본 스토리보드로 같은 작품을 재현하세요.

### 도시는 내리는 비를 어떻게 받아 낼까요?

[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko&case=rain#gallery)　·　[발표용](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ko)　·　[자동 재생](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ko)　·　[원본 스토리보드](examples/story.json)

<details>
<summary>응용 프롬프트 복사</summary>

```text
$ppt-step-presentation 초등학생에게 빗물정원이 물웅덩이를 줄이는 원리를 설명해 주세요. 같은 비가 내리는 두 거리를 나란히 놓고 유출, 저장, 침투, 넘침을 애니메이션으로 보여 주세요. 물의 양은 예시이며 토양과 강수량에 따라 달라진다고 밝혀 주세요. 그림 속 글자, 자막, 발표 대본을 지원하는 10개 언어로 작성하고 발표용 HTML과 자동 재생용 HTML 두 파일을 오프라인에서 테스트해 전달해 주세요.
```

</details>

### 비행기는 어떻게 날까?

[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko&case=flight#gallery)　·　[발표용](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=ko)　·　[자동 재생](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=ko)　·　[원본 스토리보드](examples/flight.json)

<details>
<summary>응용 프롬프트 복사</summary>

```text
$ppt-step-presentation 중학생에게 날개의 양력을 설명해 주세요. 날개 단면에 기류, 받음각, 압력의 방향을 표시하세요. 압력의 합력과 아래로 휘는 기류로 같은 양력을 설명하고 중복 계산, 동일 통과 시간, 받음각이 클수록 좋다는 오해를 피하세요. 그림 속 글자, 자막, 발표 대본을 지원하는 10개 언어로 작성하고 발표용 HTML과 자동 재생용 HTML 두 파일을 오프라인에서 테스트해 전달해 주세요.
```

</details>

### 신경망은 어떻게 고양이를 알아볼까요?

[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko&case=cat#gallery)　·　[발표용](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=ko)　·　[자동 재생](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=ko)　·　[원본 스토리보드](examples/cat.json)

<details>
<summary>응용 프롬프트 복사</summary>

```text
$ppt-step-presentation 초보자에게 신경망이 고양이를 알아보는 방법을 설명해 주세요. 직접 그린 고양이의 픽셀을 확대하고 합성곱 창을 움직여 경계 반응이 분류 단서로 모이는 과정을 보여 주세요. 원리 예시임을 밝히고 임의의 정확도나 뉴런의 고정된 의미를 제시하지 마세요. 그림 속 글자, 자막, 발표 대본을 지원하는 10개 언어로 작성하고 발표용 HTML과 자동 재생용 HTML 두 파일을 오프라인에서 테스트해 전달해 주세요.
```

</details>

### 커피 한 잔의 세계 여행

[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko&case=coffee#gallery)　·　[발표용](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=ko)　·　[자동 재생](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=ko)　·　[원본 스토리보드](examples/coffee.json)

<details>
<summary>응용 프롬프트 복사</summary>

```text
$ppt-step-presentation 커피 애호가에게 빨간 열매가 커피 한 잔이 되는 과정을 보여 주세요. 같은 원두의 수확, 과육 제거, 건조, 탈곡, 로스팅, 분쇄, 추출을 따라가세요. 지도에서 브라질부터 포르투갈까지 배를 움직이고 예시 항로라고 밝히세요. 무역량이나 실시간 위치를 꾸며 내지 마세요. 그림 속 글자, 자막, 발표 대본을 지원하는 10개 언어로 작성하고 발표용 HTML과 자동 재생용 HTML 두 파일을 오프라인에서 테스트해 전달해 주세요.
```

</details>

### 순차 작업에서 AI 병렬 탐색으로

[온라인 체험](https://r130201704.github.io/ppt-step-presentation/?lang=ko&case=parallel#gallery)　·　[발표용](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=ko)　·　[자동 재생](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=ko)　·　[원본 스토리보드](examples/parallel.json)

<details>
<summary>응용 프롬프트 복사</summary>

```text
$ppt-step-presentation 제품 개발팀에 가상의 A, B, C 업무를 순차로 진행할 때와 병렬로 탐색할 때를 같은 시간축에 비교해 주세요. 기획자가 상황과 요구 사항을 사분면에 넣고 엔지니어가 방법과 주요 단계를 정하면 AI가 병렬로 시제품을 만듭니다. 엔지니어가 각각 검증하고 시연한 뒤 함께 우선순위를 검토하고 한 번에 한 항목씩 재설계하고 검증합니다. 70%는 탐색 한계, 100%는 인도를 뜻하는 역할 분담의 비유입니다. 효율 수치를 꾸며 내지 마세요. 그림 속 글자, 자막, 발표 대본을 지원하는 10개 언어로 작성하고 발표용 HTML과 자동 재생용 HTML 두 파일을 오프라인에서 테스트해 전달해 주세요.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## 나만의 애니메이션 만들기

**[스킬 다운로드 · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Python 3.9 이상을 설치하고 스킬 ZIP 파일을 다운로드해 압축을 풉니다. 같은 이름의 폴더가 있다면 먼저 백업하세요. 압축을 푼 스킬 폴더를 `~/.codex/skills/ppt-step-presentation` 경로에 놓고 Codex를 다시 시작하세요.

```text
$ppt-step-presentation 스킬로 손을 손전등에 가까이 대면 벽에 생긴 그림자가 왜 커지는지 초등학생에게 설명하는 애니메이션 슬라이드 두 장을 만들어 주세요. 빛의 경로, 손, 그림자에 한국어와 영어로 이름을 붙이고 자막과 발표 대본도 두 언어로 작성해 주세요. 발표용 HTML과 자동 재생용 HTML을 각각 만들고 두 파일의 동작과 언어 전환을 오프라인에서 확인해 주세요.
```

## 사용 안내

[버전 안내 v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
