---
kind: deck
deck_id: altavista
category: brand
summary: AltaVistaの経営層向けAI導入提案書。投資判断と実行計画の合意に使う。
keywords: [AltaVista, 提案書, AI導入]
primary_color: "#0059DB"
replication_mode: mirror
native_structure_mode: structured
retain_unused_layouts: true
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
source_viewbox: "0 0 1280 720"
page_count: 27
---

# AltaVista — Design Specification

## I. Template Overview

製造・卸売業の経営層と業務責任者が、課題と導入効果、投資条件、次の行動を検討するための説明・配布兼用の提案書。原本は AltaVista_全27レイアウト_空欄.pptx。

## II. Color Scheme

- Background: #FFFFFF
- Text: #0D1016
- Primary: #0059DB
- Accent: #073372
- Secondary text: #526174

数値の強調は論点に絞る。

## III. Typography

日本語は Meiryo UI、欧文は Arial。原本の文字枠・サイズを保ち、結論が収まらない場合は文章を短くする。

## IV. Signature Design Elements

ユーザー指定を優先。用途はファイル名（`chapter`、`ending` 等）でなく下表の日本語名で判断する。

- **表紙**　冒頭に001〜004から1枚（任意）。ユーザーの指定がなければ自分で選ばず、`python3 -c "import random; print(random.choice(['001_cover', '002_chapter', '003_chapter', '004_chapter']))"` を資料ごとに1回だけ実行し、出た1枚を使う。同じ資料の修正では選び直さない。
- **区切り**　目次（005）・章扉（006）は任意。白紙（027）は全面図などに使い、位置は自由。
- **本文の外枠**　5種から原則1種を選び、見出し帯・ロゴ・タイトル位置を統一。迷ったら本文1「白地と横組み」（標準は `007_chapter.svg`）。本編と付録など役割が異なる場合のみ別枠を使う。話題や図表だけでは変えない。
- **機密区分**　全編で標準（既定）・関係者限り・社内限定・厳秘の指定区分に統一。表示のみで閲覧権限は変わらない。
- **本文の表現**　本文20種の図表領域は共通。結論を見出しに置き、根拠に応じて表・工程図・数値強調、列数、余白を各ページで調整。ロゴ・区分・著作権表示を避ける。

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Slots |
| --- | --- | --- | --- | --- |
| `001_cover.svg` | master_01 | layout_01 | 表紙 01　切り欠き | slot-layout_01-10: title, slot-layout_01-11: subtitle, slot-layout_01-12: body |
| `002_chapter.svg` | master_01 | layout_02 | 表紙 08　三角の版 | slot-layout_02-69: title, slot-layout_02-70: subtitle, slot-layout_02-71: body |
| `003_chapter.svg` | master_01 | layout_03 | 表紙 11　製図 | slot-layout_03-73: title, slot-layout_03-74: subtitle, slot-layout_03-75: body |
| `004_chapter.svg` | master_01 | layout_04 | 表紙 12　採光 | slot-layout_04-6: body, slot-layout_04-7: title, slot-layout_04-8: subtitle |
| `005_chapter.svg` | master_01 | layout_05 | 目次 | slot-layout_05-8: title, slot-layout_05-9: body, slot-layout_05-11: body, slot-layout_05-14: body, slot-layout_05-17: body, slot-layout_05-20: body, slot-layout_05-23: body, slot-layout_05-24: slide-number |
| `006_chapter.svg` | master_01 | layout_06 | 章扉 | slot-layout_06-9: body, slot-layout_06-10: title, slot-layout_06-11: body, slot-layout_06-12: slide-number |
| `007_chapter.svg` | master_01 | layout_07 | 本文 1　白地と横組み ／ 標準 | slot-layout_07-7: title, slot-layout_07-8: body, slot-layout_07-9: body, slot-layout_07-10: body, slot-layout_07-12: slide-number |
| `008_chapter.svg` | master_01 | layout_08 | 本文 1　白地と横組み ／ 関係者限り | slot-layout_08-9: title, slot-layout_08-10: body, slot-layout_08-11: body, slot-layout_08-12: body, slot-layout_08-14: slide-number |
| `009_chapter.svg` | master_01 | layout_09 | 本文 1　白地と横組み ／ 社内限定 | slot-layout_09-9: title, slot-layout_09-10: body, slot-layout_09-11: body, slot-layout_09-12: body, slot-layout_09-14: slide-number |
| `010_chapter.svg` | master_01 | layout_10 | 本文 1　白地と横組み ／ 厳秘 | slot-layout_10-9: title, slot-layout_10-10: body, slot-layout_10-11: body, slot-layout_10-12: body, slot-layout_10-14: slide-number |
| `011_chapter.svg` | master_01 | layout_11 | 本文 2　墨の帯と横組み ／ 標準 | slot-layout_11-7: title, slot-layout_11-8: body, slot-layout_11-9: body, slot-layout_11-10: body, slot-layout_11-12: slide-number |
| `012_chapter.svg` | master_01 | layout_12 | 本文 2　墨の帯と横組み ／ 関係者限り | slot-layout_12-9: title, slot-layout_12-10: body, slot-layout_12-11: body, slot-layout_12-12: body, slot-layout_12-14: slide-number |
| `013_chapter.svg` | master_01 | layout_13 | 本文 2　墨の帯と横組み ／ 社内限定 | slot-layout_13-9: title, slot-layout_13-10: body, slot-layout_13-11: body, slot-layout_13-12: body, slot-layout_13-14: slide-number |
| `014_chapter.svg` | master_01 | layout_14 | 本文 2　墨の帯と横組み ／ 厳秘 | slot-layout_14-9: title, slot-layout_14-10: body, slot-layout_14-11: body, slot-layout_14-12: body, slot-layout_14-14: slide-number |
| `015_chapter.svg` | master_01 | layout_15 | 本文 3　濃紺の帯とシンボル ／ 標準 | slot-layout_15-7: title, slot-layout_15-8: body, slot-layout_15-9: body, slot-layout_15-10: body, slot-layout_15-12: slide-number |
| `016_chapter.svg` | master_01 | layout_16 | 本文 3　濃紺の帯とシンボル ／ 関係者限り | slot-layout_16-9: title, slot-layout_16-10: body, slot-layout_16-11: body, slot-layout_16-12: body, slot-layout_16-14: slide-number |
| `017_chapter.svg` | master_01 | layout_17 | 本文 3　濃紺の帯とシンボル ／ 社内限定 | slot-layout_17-9: title, slot-layout_17-10: body, slot-layout_17-11: body, slot-layout_17-12: body, slot-layout_17-14: slide-number |
| `018_chapter.svg` | master_01 | layout_18 | 本文 3　濃紺の帯とシンボル ／ 厳秘 | slot-layout_18-9: title, slot-layout_18-10: body, slot-layout_18-11: body, slot-layout_18-12: body, slot-layout_18-14: slide-number |
| `019_chapter.svg` | master_01 | layout_19 | 本文 4　白地とシンボル ／ 標準 | slot-layout_19-6: title, slot-layout_19-7: body, slot-layout_19-8: body, slot-layout_19-9: body, slot-layout_19-11: slide-number |
| `020_chapter.svg` | master_01 | layout_20 | 本文 4　白地とシンボル ／ 関係者限り | slot-layout_20-8: title, slot-layout_20-9: body, slot-layout_20-10: body, slot-layout_20-11: body, slot-layout_20-13: slide-number |
| `021_chapter.svg` | master_01 | layout_21 | 本文 4　白地とシンボル ／ 社内限定 | slot-layout_21-8: title, slot-layout_21-9: body, slot-layout_21-10: body, slot-layout_21-11: body, slot-layout_21-13: slide-number |
| `022_chapter.svg` | master_01 | layout_22 | 本文 4　白地とシンボル ／ 厳秘 | slot-layout_22-8: title, slot-layout_22-9: body, slot-layout_22-10: body, slot-layout_22-11: body, slot-layout_22-13: slide-number |
| `023_chapter.svg` | master_01 | layout_23 | 本文 5　左の切り欠き ／ 標準 | slot-layout_23-4: title, slot-layout_23-5: body, slot-layout_23-6: body, slot-layout_23-7: body, slot-layout_23-9: slide-number |
| `024_chapter.svg` | master_01 | layout_24 | 本文 5　左の切り欠き ／ 関係者限り | slot-layout_24-6: title, slot-layout_24-7: body, slot-layout_24-8: body, slot-layout_24-9: body, slot-layout_24-11: slide-number |
| `025_chapter.svg` | master_01 | layout_25 | 本文 5　左の切り欠き ／ 社内限定 | slot-layout_25-6: title, slot-layout_25-7: body, slot-layout_25-8: body, slot-layout_25-9: body, slot-layout_25-11: slide-number |
| `026_chapter.svg` | master_01 | layout_26 | 本文 5　左の切り欠き ／ 厳秘 | slot-layout_26-6: title, slot-layout_26-7: body, slot-layout_26-8: body, slot-layout_26-9: body, slot-layout_26-11: slide-number |
| `027_ending.svg` | master_01 | layout_27 | 白紙 | none |

Slots `none` means the source package declared no PowerPoint placeholder; editable text targets are listed in `template_execution/<prototype>.text-slots.json`.

### Source Preservation Map

Source package SHA-256: `55d984dde176ce672183b6999bd6e0a131588d32b7bcd658b81db7e5c9248bac`

| Source slide | Template | Master | Layout |
| --- | --- | --- | --- |
| 1 | `001_cover.svg` | master_01 | layout_01 |
| 2 | `002_chapter.svg` | master_01 | layout_02 |
| 3 | `003_chapter.svg` | master_01 | layout_03 |
| 4 | `004_chapter.svg` | master_01 | layout_04 |
| 5 | `005_chapter.svg` | master_01 | layout_05 |
| 6 | `006_chapter.svg` | master_01 | layout_06 |
| 7 | `007_chapter.svg` | master_01 | layout_07 |
| 8 | `008_chapter.svg` | master_01 | layout_08 |
| 9 | `009_chapter.svg` | master_01 | layout_09 |
| 10 | `010_chapter.svg` | master_01 | layout_10 |
| 11 | `011_chapter.svg` | master_01 | layout_11 |
| 12 | `012_chapter.svg` | master_01 | layout_12 |
| 13 | `013_chapter.svg` | master_01 | layout_13 |
| 14 | `014_chapter.svg` | master_01 | layout_14 |
| 15 | `015_chapter.svg` | master_01 | layout_15 |
| 16 | `016_chapter.svg` | master_01 | layout_16 |
| 17 | `017_chapter.svg` | master_01 | layout_17 |
| 18 | `018_chapter.svg` | master_01 | layout_18 |
| 19 | `019_chapter.svg` | master_01 | layout_19 |
| 20 | `020_chapter.svg` | master_01 | layout_20 |
| 21 | `021_chapter.svg` | master_01 | layout_21 |
| 22 | `022_chapter.svg` | master_01 | layout_22 |
| 23 | `023_chapter.svg` | master_01 | layout_23 |
| 24 | `024_chapter.svg` | master_01 | layout_24 |
| 25 | `025_chapter.svg` | master_01 | layout_25 |
| 26 | `026_chapter.svg` | master_01 | layout_26 |
| 27 | `027_ending.svg` | master_01 | layout_27 |

全27ページから参照するマスター1件、レイアウト27件を保持。除外なし。

## VI. Assets

原本の背景画像とロゴ・装飾を元の位置で使用。外部作例は含まない。

## VII. Fork preset

In Template Application (Guided Stage 2 or Quick), name the recurring body frame and role exceptions. Check §IV before drawing. For new content, keep one PowerPoint Layout key per frame and vary slide evidence. Mirror only exact reproductions.

005–026 carry a `slide-number` slot. Keep it on every page and set its single run to the page’s own number, without zero padding.

Export adds every Layout the deck does not use to PowerPoint’s new-slide picker (`retain_unused_layouts`). Never list them in the lock or add pages for them.

AltaVista owns visuals and framing. With `mbb-consulting`, lead with the answer. Support one claim per body slide with editable evidence, units, assumptions and sources. Separate facts, estimates and proposals. Let evidence dictate side columns and exhibit count.
