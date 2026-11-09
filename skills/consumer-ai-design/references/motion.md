# 모션

움직임은 두 종류다. 시간에 따라 한 번 일어나는 **등장·상태 전환**과, 스크롤 위치에
묶인 **스크롤 연동**. 이징은 세 개이고 각자 맡은 역할이 있다.

## 0. 공통 규칙

- 움직이는 속성은 `transform`, `opacity`, `filter: blur()`뿐이다. 크기·위치
  속성(`width`, `top`, `margin`)을 애니메이션하지 않는다.
- hover는 **불투명도**로 반응한다(단계 1 ↔ .72). 확대는 엠블럼 이미지 한 곳의
  미세 확대(1.04)만 허용한다.
- 눌림(active)은 80ms 안에 반응한다. 손을 뗄 때는 hover 시간으로 돌아온다.
- 스프링·바운스·오버슈트를 쓰지 않는다.

## 1. 이징 세 개의 역할

| 토큰 | 곡선 | 역할 | 지속 |
| --- | --- | --- | --- |
| `--cai-ease-sheet` | `cubic-bezier(.32, .72, 0, 1)` | 시트형 감속. 사용자가 일으킨 상태 전환: 아코디언, 상단바 숨김, 메뉴, 칩 트랙 이동 | 320ms / 트랙 560ms |
| `--cai-ease-rise` | `cubic-bezier(.22, 1, .36, 1)` (easeOutQuint) | 상승 스태거. 스크롤로 처음 보일 때 제목·리드·버튼이 아래에서 올라와 자리 잡음 | 880ms |
| blur-in | `--cai-ease-rise` + `filter: blur()` | 미디어와 엠블럼이 처음 보일 때 초점이 맞듯 선명해짐 | 880ms |

사용자가 누른 것은 빠르게 끝나야 하므로 sheet, 페이지가 스스로 보여 주는 것은 길게
가라앉아야 하므로 rise. 두 곡선을 서로의 자리에 바꿔 쓰지 않는다.

## 2. 상승 스태거

```css
.cai-rise {
  opacity: 0;
  transform: translateY(var(--cai-rise));
  transition: opacity var(--cai-dur-rise) var(--cai-ease-rise),
              transform var(--cai-dur-rise) var(--cai-ease-rise);
  transition-delay: calc(var(--i, 0) * var(--cai-stagger));
}
.cai-rise[data-visible="true"] { opacity: 1; transform: none; }
```

- **상승 거리 = 그 블록 h1 크기 × 0.4**, 4의 배수로 반올림(데스크톱 24, 모바일 16).
  글자가 클수록 더 멀리서 올라와야 같은 무게로 보인다.
- **스태거 지연 = 120ms × 순번**, 최대 셋째 요소까지(제목 0, 리드 1, 버튼 2). 넷째부터는
  셋째와 같이 나온다. 카드 그리드에는 스태거를 걸지 않고 그리드 전체를 한 번에 올린다.
- `IntersectionObserver`(threshold .2)로 `data-visible`을 켠다. 한 번 켜면 끄지 않는다.

## 3. blur-in

```css
.cai-blur-in {
  opacity: 0; filter: blur(var(--cai-blur-in));
  transition: opacity var(--cai-dur-rise) var(--cai-ease-rise),
              filter var(--cai-dur-rise) var(--cai-ease-rise);
}
.cai-blur-in[data-visible="true"] { opacity: 1; filter: none; }
```

미디어(히어로 영상, 기기 목업, 엠블럼)에만 쓴다. 글자에 blur-in을 걸지 않는다.

## 4. 스크롤 연동

스크롤 진행에 따른 곡선 수치(시작 지점, 진행 구간 길이, 보간 곡선)는 이 스킬이
정하지 않는다. 페이지 길이와 콘텐츠 높이에 따라 달라지므로 **프로젝트에서 정한다.**
여기서는 구현 방식만 고정한다.

**공통 구현**

- 스크롤 진행값 `p ∈ [0, 1]`을 블록마다 하나 계산해 CSS 변수(`--p`)로 넘긴다.
  가능하면 CSS `animation-timeline: view()` / `scroll()`을 쓰고, 지원하지 않으면
  `requestAnimationFrame` 안에서 `getBoundingClientRect()`로 계산한다.
- `scroll` 이벤트에서 레이아웃을 바꾸지 않는다. 값만 쓰고 그리기는 rAF에 맡긴다.

**(a) sticky 배경 크로스페이드 — 면 전환**

흰 면에서 검정 신뢰 구간으로 넘어가는 구간에 화면 높이의 sticky 배경 레이어를
깔고, 진행값에 따라 흰 → `--cai-dusk` → 검정으로 섞는다. 글자색도 같은 진행값의
중간 지점에서 `ink` → 흰색으로 한 번에 바꾼다(중간 회색 글자를 거치지 않는다 —
대비가 가장 낮은 순간이 생긴다).

```css
.cai-fade-stage { position: sticky; top: 0; height: 100svh; z-index: -1;
  background: color-mix(in oklch, var(--cai-paper), var(--cai-night) calc(var(--p) * 100%)); }
```

`color-mix`가 없는 환경에서는 흰 레이어와 검정 레이어를 겹쳐 위 레이어의 `opacity`를
`1 - p`로 바꾼다.

**(b) 커튼 리빌**

본문(`.cai-main`)이 푸터 위로 걷히는 동안 푸터 콘텐츠는 상승 스태거처럼 올라온다.
진행값을 푸터의 `translateY`와 `opacity`에 묶는다. 본문의 아래쪽 그림자는 걷히는
동안에만 보이고, 푸터가 다 드러나면 0으로 내린다.

**(c) 진행 바 동기화**

태스크 칩의 진행 바와 기기 목업 속 장면은 같은 시계를 쓴다. 영상이면
`timeupdate`의 `currentTime / duration`, 스크롤 연동이면 `--p`를 그대로 진행 바
`scaleX`에 넣는다. 장면이 바뀌는 순간 활성 칩(`aria-pressed`)을 바꾸고 트랙을
sheet 이징으로 그 칩 가운데로 옮긴다. 사용자가 칩을 누르면 해당 장면으로 이동한다.

**(d) 방향 감지 상단바**

```js
let last = scrollY;
addEventListener("scroll", () => {
  const y = scrollY;
  if (Math.abs(y - last) < 8) return;           // 미세 흔들림 무시
  bar.dataset.hidden = String(y > last && y > bar.offsetHeight);
  last = y;
}, { passive: true });
```

아래로 내리면 숨고, 위로 조금만 올려도 나타난다. 키보드 포커스가 상단바 안에 있으면
숨기지 않는다.

## 5. 접근성 — reduced-motion은 전부 막는다

`prefers-reduced-motion: reduce`이면 이 문서의 모든 움직임을 끈다. 일부만 남기지
않는다.

```css
@media (prefers-reduced-motion: reduce) {
  .cai-rise, .cai-blur-in { opacity: 1; transform: none; filter: none; transition: none; }
  .cai-bar { transition: none; }
  .cai-bar[data-hidden="true"] { transform: none; }
  .cai-fade-stage { background: var(--cai-bg); }
  .cai-chips__track { scroll-behavior: auto; }
  .cai-trust-card__visual img { transition: none; transform: none; }
}
```

- 스크롤 연동은 진행값 계산 자체를 멈추고 최종 상태(각 구간의 목적 면)를 바로
  보여 준다. 면 전환은 크로스페이드 대신 섹션 경계에서 바로 바뀐다.
- 영상은 자동 재생하지 않고 포스터를 보여 준다. 진행 바는 숨기고 칩은 누를 때만
  장면을 바꾼다.
- 커튼 리빌은 일반 흐름의 푸터로 바뀐다(sticky 해제, 그림자 0).
