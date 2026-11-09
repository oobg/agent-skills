# 신뢰 구간 금속 엠블럼 — 이미지 프롬프트 모듈

신뢰 구간(검정 면)에서만 쓰는 이미지 어휘다. 흰 면의 미디어가 색과 일상을 맡는다면,
검정 면의 엠블럼은 무채색 금속 하나로 "단단하게 지켜진다"는 감각을 맡는다.

**이 스킬은 프롬프트만 낸다. 실제 생성은 사용자가 `/gpt-image-gen`을 직접 호출했을 때만 그 스킬로 넘긴다.**
이미지가 있으면 좋아 보인다는 이유로 생성을 시작하거나 권하지 않는다. 프롬프트를
완성해 건네고, 사용자가 생성 스킬을 직접 부르면 그 프롬프트를 그대로 넘긴다.

## 1. 프롬프트 구조

프롬프트 = **고정 블록** + **슬롯** + **금지 블록**. 고정 블록과 금지 블록은 시스템이
그대로 덧붙이고, 사용자(또는 페이지 맥락)는 슬롯만 채운다. 고정 블록을 고쳐 쓰면
엠블럼끼리 재질·조명이 달라져 한 세트로 보이지 않는다.

| 슬롯 | 채우는 것 | 규칙 |
| --- | --- | --- |
| `{CONCEPT}` | 이 섹션이 증명하는 개념 하나 | 한국어 명사 하나. 둘이면 엠블럼을 나눈다 |
| `{OBJECT}` | 그 개념을 지는 사물 하나 | 손에 쥘 만한 크기의 단순한 금속 물체 |
| `{MOTIF}` | 사물에 새긴 각인 하나, 음각(engraved) 또는 돌출(raised) | 기호·패턴만. 글자·숫자 금지 |
| `{LAYOUT}` | 구도 | 단일 / 같은 것 2개 나란히 / 같은 것 2개 상태 대비(위아래) / 3개 이하 세트 |
| `{MODE}` | 비율·배경 모드 | 1:1 고정, 알파 투명 또는 순검정 |

## 2. 모티프 고르기 — 개념 하나 → 사물 하나 → 각인 하나

1. 섹션 제목이 약속하는 것을 명사 하나로 줄인다(`{CONCEPT}`).
2. 그 명사를 손으로 만질 수 있는 물체 하나로 옮긴다(`{OBJECT}`). 물체는 단순한
   기본 형태(원판, 블록, 원통, 다이얼, 링, 판)에서 고른다.
3. 물체에 각인 하나를 새긴다(`{MOTIF}`). 음각이면 홈과 그림자로, 돌출이면 얇은
   모서리 하이라이트로 읽힌다. 각인은 하나다. 각인이 둘 필요하면 개념이 둘이다.
4. 글자, 숫자, 로고, 실제 서비스의 아이콘 모양을 각인하지 않는다.

예시 매핑(재료 예시다. 같은 페이지에서 같은 사물을 두 번 쓰지 않는다).

| 개념 | 사물 | 각인 |
| --- | --- | --- |
| 동의 | 둥근 회전 다이얼 | 체크 표시 모양 돌출 하나 |
| 인증 | 얇은 원형 메달리온 | 동심 곡선 지문 패턴 음각 |
| 기록 | 짧은 원통 | 일정 간격 가로 눈금선 음각 |
| 삭제 | 가운데가 비스듬히 갈라져 살짝 벌어진 원판 | 갈라진 면을 따라 얇은 홈 |
| 분리 | 둥근 모서리 블록 | 가운데 원형 오목 홈 |
| 백업 | 포개진 얇은 원판 | 맨 위 원판에 둥근 순환 화살표 돌출 |
| 알림 | 짧은 다이얼 노브 | 바깥 둘레 동심 파동 고리 음각 |
| 암호화 | 낮은 원형 볼트 머리 | 육각 격자 패턴 음각 |
| 보관 기간 | 납작한 링 | 둘레를 따라 짧은 눈금 열두 개 음각 |
| 익명화 | 매끈한 타원 조약돌 | 표면 일부를 덮는 미세 점 격자 음각 |

## 3. 고정 블록

```text
A single studio product render of a small machined metal object, brushed stainless steel
and titanium, fine hairline brushed grain running in one direction, concentric spin finish
on any round face, small chamfered edges with a thin crisp edge highlight, near-neutral
very slightly warm grey metal. Lighting: one large soft softbox key light from above and
slightly top-left, gradual falloff from bright top to darker bottom, medium contrast,
no harsh specular glare, no floor and no contact shadow so the object appears to float.
Camera: near-frontal, slightly above, or a gentle three-quarter top view, long lens with
low distortion. Composition: centered and symmetric, the object's bounding box spans about
60 to 85 percent of the frame width, generous even margin, no props. Square 1:1 image,
rendered at twice the display size.
```

**배경 모드 (`{MODE}`)** — 둘 중 하나를 붙인다.

```text
Background: fully transparent alpha background, clean anti-aliased edges, export as PNG or WebP with alpha.
```

```text
Background: solid pure black #000000, perfectly flat, edge to edge, identical to the page background so no boundary is visible.
```

**색.** 금속은 무채색만 쓴다. 예외는 하나, 상태를 표시하는 작은 점이나 면 한 곳에
`tokens.css`의 포인트 색(`--cai-accent-on-night`의 hex)을 넣는 경우다. 프롬프트에는
`{ACCENT}` 자리에 그 hex를 넣는다. 한 페이지에서 이 예외는 한 번만 쓴다.

## 4. 금지 블록

```text
Avoid: any text, letters, numbers or characters; logos or brand marks; any color other than
neutral metal (and the single allowed accent if specified); more than three separate parts;
floor shadow, contact shadow or reflection on a surface; glossy chrome mirror glare or blown
highlights; background gradient, vignette or texture; props; hands; people; scenery or room.
```

## 5. 템플릿

모든 템플릿은 `[고정 블록] + 아래 문단 + [배경 모드] + [금지 블록]` 순서로 붙인다.
아래 예시는 합성 개념이다.

**(1) 단일 오브젝트** — 신뢰 카드 비주얼, 제목 위 엠블럼의 기본형.
개념 "암호화", 사물 볼트 머리, 각인 육각 격자.

```text
Subject: one low round bolt head, thick and slightly domed, with a fine hexagonal lattice
pattern engraved across its top face, the lattice reading as shallow precise grooves.
```

**(2) 쌍** — 같은 것 두 개를 나란히 두어 "나뉘어 있다"를 보인다.
개념 "분리", 사물 둥근 모서리 블록, 각인 원형 오목 홈.

```text
Subject: two identical rounded-corner metal blocks placed side by side with a clear even gap
between them, each with a single shallow circular recess machined into its front face.
Both blocks share the same orientation and size.
```

**(3) 상태 대비 쌍** — 같은 것 두 개를 위아래로 두어 상태 변화를 보인다. 포인트 색
예외를 쓰는 유일한 자리다.
개념 "알림", 사물 다이얼 노브, 각인 동심 파동 고리.

```text
Subject: two identical short metal dial knobs stacked vertically with an even gap, each with
concentric ripple rings engraved around its outer rim. The upper knob is in the resting
position with a small plain metal indicator dot. The lower knob is rotated a quarter turn and
its indicator dot is a single small inset of {ACCENT}, the only colored element in the image.
```

**(4) 세트** — 3개 이하. 부품이 늘수록 개념이 흐려지므로 셋을 넘기지 않는다.
개념 "백업", 사물 포개진 원판, 각인 순환 화살표.

```text
Subject: a set of three thin identical metal discs stacked with small even spacing, slightly
offset so each edge is visible, the top disc carrying one raised circular arrow loop symbol
in low relief. Exactly three parts.
```

**(5) 기존 이미지 수정** — 재질·조명·카메라·배경은 유지하고 모티프만 바꾼다.
이미 만든 엠블럼과 한 세트로 맞출 때 쓴다. 원본 이미지를 함께 넘긴다.

```text
Edit the attached image. Keep the metal material, brushed grain, edge chamfers, lighting
direction and falloff, camera angle, framing and background exactly as they are. Change only
the engraved motif: replace it with fine horizontal tick lines evenly spaced around the
cylinder's side, engraved as shallow grooves. Do not add text, color, parts or shadows.
```

## 6. 화면 배치

- **키비주얼이 아니다.** 화면 한가운데를 채우는 히어로 이미지로 쓰지 않는다.
- 자리는 둘뿐이다.
  - 제목 위 엠블럼: 폭은 h1 크기의 2.5배 안팎(데스크톱 h1 60이면 150, 모바일 36이면 90), 제목과의
    간격은 h1 크기의 0.4배.
  - 신뢰 카드 비주얼 영역 중앙: 영역 폭의 절반 안팎(`patterns.md` §5).
- 이미지에 CSS `box-shadow`, `filter`, `drop-shadow`, 테두리를 주지 않는다. 그림자와
  하이라이트는 이미지 안에 이미 있다.
- hover는 미세 확대(scale 1.04)만. reduced-motion이면 확대하지 않는다.
- 순검정 배경 모드는 바탕이 정확히 `#000000`인 면에만 놓는다. 카드처럼 바탕이
  조금이라도 밝으면 알파 투명 모드를 쓴다.
- 장식 이미지이므로 대체 텍스트는 비운다(`alt=""`). 의미는 옆 제목이 전한다.

## 7. 검수 체크리스트

생성된 이미지를 받으면 페이지에 넣기 전에 확인한다.

- [ ] 글자·숫자·글자처럼 보이는 획이 섞여 들어오지 않았는가
- [ ] 금속이 무채색인가. 파랑·금색 기운이 돌지 않는가(포인트 예외 한 점 제외)
- [ ] 바닥 그림자·접지 그림자·바닥 반사가 없는가
- [ ] 부품 수가 지정한 개수(최대 3)와 같은가
- [ ] 배경 경계가 보이지 않는가 — 검정 배경 모드면 페이지 위에 올렸을 때 사각형
      테두리가 드러나지 않는가, 알파 모드면 가장자리에 흰 테두리가 남지 않았는가
- [ ] 번쩍이는 반사광이나 하얗게 날아간 부분이 없는가
- [ ] 같은 페이지의 다른 엠블럼과 조명 방향·재질 결이 같은가
- [ ] bbox가 프레임 폭의 60~85% 안인가, 가운데 정렬인가
- [ ] 소품·손·배경 장면이 없는가

하나라도 어긋나면 템플릿 (5)로 그 부분만 고치는 수정 프롬프트를 만든다.
