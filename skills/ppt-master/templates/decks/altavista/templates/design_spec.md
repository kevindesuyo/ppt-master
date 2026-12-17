---
kind: deck
deck_id: altavista
category: brand
summary: AltaVistaの経営層向けAI導入提案書。投資判断と実行計画の合意に使う。
keywords: [AltaVista, 提案書, AI導入]
primary_color: "#0059DB"
replication_mode: mirror
native_structure_mode: structured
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

白 #FFFFFF を基調に墨 #0D1016、強調に青 #0059DB、補助に濃紺 #073372 とグレー #526174。数値の強調は論点に絞る。

## III. Typography

日本語は Meiryo UI、欧文は Arial。原本の文字枠・サイズを保ち、結論が収まらない場合は文章を短くする。

## IV. Signature Design Elements

27種のレイアウトから資料に合うものを選ぶ。ファイル名の `chapter` や `ending` は機械分類なので、用途は下表の日本語名に従う。ユーザーの指定を優先し、新規資料では次を基本とする。

- **表紙と区切り**　表紙を置く場合は4種（001〜004）から1つ選び、冒頭にだけ使う。目次（005）と章扉（006）は必要に応じて使う。白紙（027）は全面図などに使え、最終ページに置く必要はない。
- **本文の外枠**　本文5種から資料ごとに基本の1種を選び、見出し帯・ロゴ・タイトル位置を揃える。話題や図表の種類が変わるだけなら外枠は変えない。迷ったら本文1「白地と横組み」（標準は `007_chapter.svg`）。本編と付録を区別するなど、読み手に役割の違いを伝える場合は別の外枠も使える。同じ役割には同じ外枠を使う。
- **機密区分**　各デザインに標準・関係者限り・社内限定・厳秘の4種がある。資料全体で指定の区分に揃え、指定がなければ標準を使う。区分は表示のみで閲覧権限を変更しない。
- **本文の表現**　本文20種は図表を置く領域が共通。結論を見出しに置き、根拠に合わせて図表の種類、列数、強調の仕方、余白をページごとに決める。比較表、工程図、数値の拡大表示などを同じ外枠で自由に構成できる。ロゴ・区分・著作権表示と重ねない。

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Slots |
| --- | --- | --- | --- | --- |
| `001_cover.svg` | master_01 | layout_01 | 表紙 01　切り欠き | slot-layout_01-10: title, slot-layout_01-11: subtitle, slot-layout_01-12: body |
| `002_chapter.svg` | master_01 | layout_02 | 表紙 08　三角の版 | slot-layout_02-69: title, slot-layout_02-70: subtitle, slot-layout_02-71: body |
| `003_chapter.svg` | master_01 | layout_03 | 表紙 11　製図 | slot-layout_03-73: title, slot-layout_03-74: subtitle, slot-layout_03-75: body |
| `004_chapter.svg` | master_01 | layout_04 | 表紙 12　採光 | slot-layout_04-6: body, slot-layout_04-7: title, slot-layout_04-8: subtitle |
| `005_chapter.svg` | master_01 | layout_05 | 目次 | slot-layout_05-8: title, slot-layout_05-9: body, slot-layout_05-11: body, slot-layout_05-14: body, slot-layout_05-17: body, slot-layout_05-20: body, slot-layout_05-23: body |
| `006_chapter.svg` | master_01 | layout_06 | 章扉 | slot-layout_06-9: body, slot-layout_06-10: title, slot-layout_06-11: body |
| `007_chapter.svg` | master_01 | layout_07 | 本文 1　白地と横組み ／ 標準 | slot-layout_07-7: title, slot-layout_07-8: body, slot-layout_07-9: body, slot-layout_07-10: body |
| `008_chapter.svg` | master_01 | layout_08 | 本文 1　白地と横組み ／ 関係者限り | slot-layout_08-9: title, slot-layout_08-10: body, slot-layout_08-11: body, slot-layout_08-12: body |
| `009_chapter.svg` | master_01 | layout_09 | 本文 1　白地と横組み ／ 社内限定 | slot-layout_09-9: title, slot-layout_09-10: body, slot-layout_09-11: body, slot-layout_09-12: body |
| `010_chapter.svg` | master_01 | layout_10 | 本文 1　白地と横組み ／ 厳秘 | slot-layout_10-9: title, slot-layout_10-10: body, slot-layout_10-11: body, slot-layout_10-12: body |
| `011_chapter.svg` | master_01 | layout_11 | 本文 2　墨の帯と横組み ／ 標準 | slot-layout_11-7: title, slot-layout_11-8: body, slot-layout_11-9: body, slot-layout_11-10: body |
| `012_chapter.svg` | master_01 | layout_12 | 本文 2　墨の帯と横組み ／ 関係者限り | slot-layout_12-9: title, slot-layout_12-10: body, slot-layout_12-11: body, slot-layout_12-12: body |
| `013_chapter.svg` | master_01 | layout_13 | 本文 2　墨の帯と横組み ／ 社内限定 | slot-layout_13-9: title, slot-layout_13-10: body, slot-layout_13-11: body, slot-layout_13-12: body |
| `014_chapter.svg` | master_01 | layout_14 | 本文 2　墨の帯と横組み ／ 厳秘 | slot-layout_14-9: title, slot-layout_14-10: body, slot-layout_14-11: body, slot-layout_14-12: body |
| `015_chapter.svg` | master_01 | layout_15 | 本文 3　濃紺の帯とシンボル ／ 標準 | slot-layout_15-7: title, slot-layout_15-8: body, slot-layout_15-9: body, slot-layout_15-10: body |
| `016_chapter.svg` | master_01 | layout_16 | 本文 3　濃紺の帯とシンボル ／ 関係者限り | slot-layout_16-9: title, slot-layout_16-10: body, slot-layout_16-11: body, slot-layout_16-12: body |
| `017_chapter.svg` | master_01 | layout_17 | 本文 3　濃紺の帯とシンボル ／ 社内限定 | slot-layout_17-9: title, slot-layout_17-10: body, slot-layout_17-11: body, slot-layout_17-12: body |
| `018_chapter.svg` | master_01 | layout_18 | 本文 3　濃紺の帯とシンボル ／ 厳秘 | slot-layout_18-9: title, slot-layout_18-10: body, slot-layout_18-11: body, slot-layout_18-12: body |
| `019_chapter.svg` | master_01 | layout_19 | 本文 4　白地とシンボル ／ 標準 | slot-layout_19-6: title, slot-layout_19-7: body, slot-layout_19-8: body, slot-layout_19-9: body |
| `020_chapter.svg` | master_01 | layout_20 | 本文 4　白地とシンボル ／ 関係者限り | slot-layout_20-8: title, slot-layout_20-9: body, slot-layout_20-10: body, slot-layout_20-11: body |
| `021_chapter.svg` | master_01 | layout_21 | 本文 4　白地とシンボル ／ 社内限定 | slot-layout_21-8: title, slot-layout_21-9: body, slot-layout_21-10: body, slot-layout_21-11: body |
| `022_chapter.svg` | master_01 | layout_22 | 本文 4　白地とシンボル ／ 厳秘 | slot-layout_22-8: title, slot-layout_22-9: body, slot-layout_22-10: body, slot-layout_22-11: body |
| `023_chapter.svg` | master_01 | layout_23 | 本文 5　左の切り欠き ／ 標準 | slot-layout_23-4: title, slot-layout_23-5: body, slot-layout_23-6: body, slot-layout_23-7: body |
| `024_chapter.svg` | master_01 | layout_24 | 本文 5　左の切り欠き ／ 関係者限り | slot-layout_24-6: title, slot-layout_24-7: body, slot-layout_24-8: body, slot-layout_24-9: body |
| `025_chapter.svg` | master_01 | layout_25 | 本文 5　左の切り欠き ／ 社内限定 | slot-layout_25-6: title, slot-layout_25-7: body, slot-layout_25-8: body, slot-layout_25-9: body |
| `026_chapter.svg` | master_01 | layout_26 | 本文 5　左の切り欠き ／ 厳秘 | slot-layout_26-6: title, slot-layout_26-7: body, slot-layout_26-8: body, slot-layout_26-9: body |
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

When AltaVista owns structure, name the recurring body prototype and any role-specific exceptions in Template Application (Default Stage 2 or Quick). Check the page sequence against §IV before drawing. For new content, reuse the layout and compose the evidence on each slide. Keep the same PowerPoint Layout key when only the content changes. Reserve literal mirroring for exact reproductions.

The page numbers on 005–026 are fixed examples. For new numbered slides, plan one adapted Layout per selected frame with a `slide-number` placeholder replacing the fixed number at its original position. Reuse that key across slides and supply the actual page number in a single run.

With `mbb-consulting`, AltaVista takes precedence on visual identity and framing. Use MBB for answer-first headlines, one claim per body page and editable evidence with units, assumptions and sources. Distinguish facts, estimates and proposals. Let the evidence determine whether a page needs a side column or several exhibits.

For AltaVista custom geometry failures only, retry with `python3 "${SKILL_DIR}/templates/decks/altavista/export_altavista.py" svg_to_pptx.py` followed by the original arguments (use `template_preview_pptx.py` for preview).
