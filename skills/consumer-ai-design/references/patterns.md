# 컴포넌트 레시피와 카피 톤

모든 값은 `tokens.css`의 `--cai-*` 변수로 쓴다. 클래스 접두사는 `cai-`, 상태는
`data-*` 속성(`data-open`, `data-hidden`, `data-active`)으로 표현한다. 컴포넌트는
면을 직접 알지 않는다. 바깥에 `data-surface="trust"`가 있으면 의미 토큰이 반전되고
컴포넌트는 그대로 따라온다.

## 0. 색의 자리 — UI 크롬은 무채색, 색은 미디어 한 레이어

- 버튼·카드·칩·상단바·아이콘은 회색 사다리와 흑백만 쓴다.
- 색은 미디어(영상, 사진, 제품 화면 캡처, 엠블럼 이미지)가 담당한다. 한 화면에서
  색을 가진 레이어는 하나다. 미디어 위에 색 칠한 UI를 또 얹지 않는다.
- 포인트 색은 `derive.md` §4의 네 자리에만 쓴다.

## 1. 반투명 블러 상단바

```css
.cai-bar {
  position: sticky; top: 0; z-index: 50;
  height: calc(var(--cai-control-h) + var(--cai-space-6));
  padding-top: env(safe-area-inset-top);
  display: flex; align-items: center; justify-content: space-between;
  padding-inline: var(--cai-gutter);
  background: var(--cai-bar-tint);
  -webkit-backdrop-filter: blur(var(--cai-blur-bar)) saturate(1.4);
  backdrop-filter: blur(var(--cai-blur-bar)) saturate(1.4);
  border-bottom: 1px solid var(--cai-line);
  transition: transform var(--cai-dur-sheet) var(--cai-ease-sheet);
}
.cai-bar[data-hidden="true"] { transform: translateY(-100%); }
.cai-bar a { color: var(--cai-fg-2); text-decoration: none; }
.cai-bar a:hover { color: var(--cai-fg); }
```

- 왼쪽 워드마크, 가운데 또는 오른쪽 텍스트 링크 3~4개, 맨 오른쪽 primary pill 하나.
- 링크는 regular, 불투명도 단계 2 → hover 단계 1. 밑줄·색 변화 없음.
- 아래로 스크롤하면 숨고 위로 올리면 나온다(`motion.md` §4).
- 720px 이하는 링크를 메뉴 버튼 하나로 접고, pill은 남긴다.

## 2. pill CTA

```css
.cai-pill {
  display: inline-flex; align-items: center; justify-content: center;
  gap: var(--cai-space-2);
  height: var(--cai-control-h);
  padding-inline: calc(var(--cai-control-h) / 2);
  border-radius: var(--cai-r-pill);
  font: var(--cai-wght-strong) var(--cai-size-body) / 1 var(--cai-font);
  letter-spacing: var(--cai-track-body);
  border: 1px solid transparent;
  cursor: pointer;
  transition: opacity var(--cai-dur-hover) linear;
}
.cai-pill[data-variant="primary"] { background: var(--cai-cta-bg); color: var(--cai-cta-fg); }
.cai-pill[data-variant="secondary"] { background: transparent; color: var(--cai-fg); border-color: var(--cai-line); }
.cai-pill:hover { opacity: .72; }
.cai-pill:active { opacity: .56; transition-duration: var(--cai-dur-press); }
```

- **면에 따라 반전한다.** 흰 면 위 primary는 검정 pill에 흰 글자, 검정 면 위
  primary는 흰 pill에 검정 글자. 토큰(`--cai-cta-*`)이 구간마다 바뀌므로 클래스를
  따로 만들지 않는다.
- secondary는 1px 아웃라인. 한 블록에 primary는 하나다.
- 포인트 색 pill을 만들지 않는다.
- 비대화형 라벨 pill(원칙 pill 줄)은 secondary 모양에 `cursor: default`, hover 없음.

## 3. 태스크 칩 캐러셀 + 진행 바 + 가장자리 페이드

앱이 해 주는 일을 짧은 부탁 문장 칩으로 보여 준다. 칩 하나가 기기 목업 속 장면
하나와 짝이다.

```html
<div class="cai-chips" data-active="2">
  <div class="cai-chips__track">
    <button class="cai-chip" aria-pressed="false">다음 주 저녁 약속 정리해줘</button>
    <button class="cai-chip" aria-pressed="true">이 영수증 금액만 모아줘</button>
    <button class="cai-chip" aria-pressed="false">내일 아침에 우산 챙기라고 알려줘</button>
  </div>
  <div class="cai-chips__progress"><span style="--p: .4"></span></div>
</div>
```

```css
.cai-chips__track {
  display: flex; gap: var(--cai-space-3);
  overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none;
  padding-inline: var(--cai-gutter);
  -webkit-mask-image: linear-gradient(90deg, transparent, #000 var(--cai-gutter),
    #000 calc(100% - var(--cai-gutter)), transparent);
  mask-image: linear-gradient(90deg, transparent, #000 var(--cai-gutter),
    #000 calc(100% - var(--cai-gutter)), transparent);
}
.cai-chip {
  flex: none; scroll-snap-align: center;
  height: var(--cai-control-h); padding-inline: var(--cai-space-5);
  border-radius: var(--cai-r-pill); border: 0;
  background: var(--cai-bg); color: var(--cai-fg-3);
  font: var(--cai-wght-strong) var(--cai-size-body) / 1 var(--cai-font);
  transition: color var(--cai-dur-hover) linear;
}
.cai-chip[aria-pressed="true"] { color: var(--cai-fg); }
.cai-chips__progress { height: 2px; margin: var(--cai-space-5) auto 0; width: 25%;
  background: var(--cai-line); border-radius: 1px; overflow: hidden; }
.cai-chips__progress span { display: block; height: 100%; background: var(--cai-fg);
  transform-origin: left; transform: scaleX(var(--p)); }
```

- 트랙 바탕은 `--cai-bg-alt`, 칩은 `--cai-bg`. 칩끼리 그림자 없이 면 차이로 뜬다.
- 칩은 기호나 작은 아이콘으로 시작할 수 있지만 색 아이콘은 쓰지 않는다.
- 진행 바는 목업 속 장면 재생과 같은 시계로 움직인다(`motion.md` §4).
- 활성 칩은 단계 1, 나머지는 단계 3. 색으로 구분하지 않는다.

## 4. 기기 목업 안 실제 제품 화면

- 목업 안에는 **실제 제품 화면**(캡처 영상 또는 실제 UI 이미지)만 넣는다. 회색
  박스·가짜 막대·Lorem 같은 자리표시자를 넣지 않는다. 화면이 없으면 목업을 빼고
  글로 설명한다.
- 목업은 떠 있는 물체이므로 `--cai-shadow-device`를 허용하는 두 곳 중 하나다.
- 화면 모서리 r = 기기 바깥 r − 베젤 두께(안쪽 = 바깥 − padding).
- 목업 폭은 데스크톱 컨테이너의 1/3 안팎, 모바일 화면 폭의 70% 이하.
- 영상은 `muted playsinline loop`, 화면 밖에서는 멈춘다. reduced-motion이면 첫
  프레임 포스터만 보여 준다.

## 5. 신뢰 구간 카드

```html
<a class="cai-trust-card" href="./privacy/storage">
  <div class="cai-trust-card__visual"><img src="emblem-storage.webp" alt="" width="160" height="160"></div>
  <p class="cai-trust-card__label">보관</p>
  <h3 class="cai-trust-card__title">대화는 30일이 지나면<br>자동으로 지워집니다</h3>
  <span class="cai-trust-card__go" aria-hidden="true">↗</span>
</a>
```

```css
.cai-trust-card {
  position: relative; display: grid; gap: var(--cai-space-2);
  padding: var(--cai-pad-card) var(--cai-pad-card) var(--cai-space-5);
  border-radius: var(--cai-r-l);
  background: var(--cai-bg-raised); color: var(--cai-fg);
  text-decoration: none; box-shadow: var(--cai-shadow-card);
}
.cai-trust-card__visual {
  aspect-ratio: 4 / 3; display: grid; place-items: center;
  border-radius: var(--cai-r-inset); background: var(--cai-bg);
  margin-bottom: var(--cai-space-3); overflow: hidden;
}
.cai-trust-card__visual img { width: 48%; height: auto;
  transition: transform var(--cai-dur-track) var(--cai-ease-sheet); }
.cai-trust-card:hover .cai-trust-card__visual img { transform: scale(1.04); }
.cai-trust-card__label { margin: 0; padding-inline: var(--cai-space-2);
  font-size: var(--cai-size-caption); color: var(--cai-fg-3); }
.cai-trust-card__title { margin: 0; padding-inline: var(--cai-space-2);
  font: var(--cai-wght-strong) var(--cai-size-lead) / var(--cai-lh-mid) var(--cai-font); }
.cai-trust-card__go { position: absolute; top: calc(var(--cai-pad-card) + var(--cai-space-3));
  right: calc(var(--cai-pad-card) + var(--cai-space-3)); color: var(--cai-fg-3); }
```

- 엠블럼 영역은 카드 안쪽 r(바깥 − padding), 바탕은 구간 기준면(검정)이라 엠블럼
  이미지의 순검정 배경 모드와 경계 없이 이어진다.
- 라벨은 caption 크기, 단계 3(텍스트 하한). 제목만으로 의미가 통하면 라벨을 뺀다.
- hover 반응은 엠블럼 미세 확대 하나다. 카드 배경색은 바꾸지 않는다.
- 오른쪽 위 ↗는 링크 카드에만. 링크가 아니면 빼고 `<div>`로 만든다.
- 3열, 720px 이하 1열. 카드 높이는 그리드가 맞추고 제목은 2줄 안에 끝낸다.

## 6. FAQ 아코디언 — 판정 먼저 답한다

```html
<details class="cai-faq">
  <summary>대화 내용이 다른 사람에게 보이나요?</summary>
  <p>아니요. 대화는 내 계정에서만 열람할 수 있고, 상담 품질 확인에도 쓰지 않습니다.</p>
</details>
```

```css
.cai-faq { border-top: 1px solid var(--cai-line); }
.cai-faq:last-of-type { border-bottom: 1px solid var(--cai-line); }
.cai-faq summary {
  list-style: none; cursor: pointer;
  display: flex; justify-content: space-between; gap: var(--cai-space-5);
  padding-block: var(--cai-space-5);
  font: var(--cai-wght-strong) var(--cai-size-lead) / var(--cai-lh-mid) var(--cai-font);
}
.cai-faq summary::after { content: "›"; transition: transform var(--cai-dur-sheet) var(--cai-ease-sheet); }
.cai-faq[open] summary::after { transform: rotate(90deg); }
.cai-faq p { margin: 0 0 var(--cai-space-5); max-width: var(--cai-measure);
  color: var(--cai-fg-2); line-height: var(--cai-lh-body); }
```

- 1px 헤어라인 리스트. 카드로 감싸지 않는다.
- 답의 첫 단어는 판정이다: "아니요.", "네.", "됩니다.", "언제든 가능합니다."
  판정 다음에 이유 한 문장, 필요하면 행동 한 문장.
- 문항은 3~5개. 그 이상은 도움말 페이지로 보낸다.

## 7. 커튼 리빌 푸터

본문이 끝나면 본문 면이 위로 걷히며 아래에 고정돼 있던 푸터가 드러난다.

```css
.cai-main {
  position: relative; z-index: 1; background: var(--cai-bg);
  border-radius: 0 0 var(--cai-r-section-end) var(--cai-r-section-end);
  box-shadow: var(--cai-shadow-lift);
}
.cai-curtain {
  position: sticky; bottom: 0; z-index: 0;
  min-height: 100svh; display: grid; place-items: center; text-align: center;
}
```

- 본문 마지막 섹션만 아래쪽 두 모서리를 둥글린다(`derive.md` §7). 들린 면의
  아래쪽 그림자는 이 순간에만 쓴다.
- 푸터 안에는 2줄 제목 하나 + primary pill 하나 + 아래 작은 링크 줄. 바탕은 미디어
  (색은 여기서 미디어가 담당) 또는 흰 면.
- 커튼이 걷히는 거리, 진행 곡선은 프로젝트에서 정한다(`motion.md` §4(b)).

## 8. 제목 2줄 수동 개행과 모바일 해제

```html
<h2 class="cai-h2">하루의 잔일은<br class="cai-br"> 앱에 맡겨 두세요</h2>
```

```css
.cai-h1, .cai-h2 { margin: 0; font-weight: var(--cai-wght-strong); text-wrap: balance; }
.cai-h1 { font-size: var(--cai-size-h1); line-height: var(--cai-lh-display); letter-spacing: var(--cai-track-h1); }
.cai-h2 { font-size: var(--cai-size-h2); line-height: var(--cai-lh-display); letter-spacing: var(--cai-track-h2); }
@media (max-width: 720px) { .cai-br { display: none; } }
```

- 데스크톱에서 2줄, 두 줄의 글자 수 차이는 4자 이내로 맞춘다.
- `<br>` 뒤에 공백을 하나 둬서 개행을 풀었을 때 단어가 붙지 않게 한다.
- 3줄 제목을 만들지 않는다. 길면 문장을 줄인다.
- eyebrow는 제목 위 caption 크기, 세미볼드, `--cai-accent`. 대문자 변환·자간
  확대 없이 한국어 그대로.

## 9. 카피 톤

| 자리 | 규칙 | 합성 예시 |
| --- | --- | --- |
| 제목 | 명사구 또는 평서 선언, 2줄 균형, 줄당 8~16자 | "기록은 남기고 / 걱정은 덜어 냅니다" |
| 리드 | 한두 문장, 40~60자, -합니다 | "필요한 순간에만 묻고, 끝나면 조용히 물러납니다." |
| 본문 | -합니다, 한 문장에 한 사실 | "사진은 기기 안에서 먼저 처리합니다." |
| 칩 | 사용자가 앱에 하는 부탁, -해줘요 / -해줘 | "이번 달 구독료만 모아줘요" |
| FAQ 질문 | 입말, -나요? / -할 수 있나요? | "탈퇴하면 기록도 같이 지워지나요?" |
| FAQ 답 | 판정 먼저, 이유 다음 | "네. 탈퇴 즉시 삭제를 시작하고 7일 안에 끝납니다." |
| CTA | 동사로 끝나는 짧은 행동 | "지금 시작하기", "앱 받기" |

- 과장 형용사를 쓰지 않는다: 혁신적인, 놀라운, 완벽한, 압도적인, 차원이 다른.
  대신 무엇을 몇 번에 해 주는지 쓴다.
- 신뢰 구간은 "안전합니다"라고 선언하지 말고 무엇을 하지 않는지, 언제 지우는지,
  누가 볼 수 있는지를 쓴다.
- 위 예시는 합성 문장이다. 실제 서비스의 카피를 가져오지 않는다. 문구 다듬기만
  필요하면 `ux-writing`으로 보낸다.
