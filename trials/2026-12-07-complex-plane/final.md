# 積は回転 複素平面の体系的解説(完成稿)

- 完成日: 2026-12-08
- 媒体: PDF(upLaTeX・jsbook・A4 2段組。『漸化式の超体系的解説』と同じ体裁)。スマホ版も同じ原稿から組む。
- 原稿: リポジトリ mas256/zenkashiki-no-chotaikei-publishing、ブランチ `claude/complex-plane-textbook`、コミット a877c5d
  - 元原稿: `複素平面/`(入口 `複素平面/複素平面.tex`、章の並び `複素平面/chapters.tex`、図 `複素平面/figures/`)
  - 生成済み原稿: `gen/複素平面/`(句読点の空白処理済み。`latexmk 複素平面.tex` でそのまま組める)
- PDF: `final-pdf/積は回転_複素平面の体系的解説_A4.pdf`(59ページ)、`final-pdf/積は回転_複素平面の体系的解説_スマホ版.pdf`(171ページ)

## 章立て
1. はじめに
2. 複素数を平面に表す
3. 積は回転と拡大
4. 回転で図形を読む(道具①: 回転比)
5. 共役と絶対値で式を読む(道具②: 共役と |z|²=z z̄)
6. 平面の変換
7. 解法の選択と演習(7.1 解法を選ぶ/7.2 標準 7問/7.3 応用 11問/7.4 発展)
8. 背景と広がり
9. 用語と公式

## 品質の確認
- 例題・演習の答えは、検証の担当が全章で再計算し誤り0件(meta/math-check/)。推敲で足した式・差し替えた問題も再計算済み。
- 組版: A4 ははみ出し0・未定義参照0。スマホ版は15pt以下のはみ出しが18か所残る。
- 経緯と採否は records/current.md と records/05-review.md。文体設定のスナップショットは meta/author-style.md。

## 組み方
```
cd gen/複素平面 && latexmk 複素平面.tex      # A4
cd gen/複素平面 && uplatex -jobname=mobile mobile.tex(3回)→ dvipdfmx mobile.dvi   # スマホ版
```
