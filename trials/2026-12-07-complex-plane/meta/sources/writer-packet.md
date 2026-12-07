# 執筆の担当への共通の作業パケット

<作業パケット>
<役割>writing-writer(執筆)。読むファイル: /home/user/doc-specs/common.md、/home/user/doc-specs/handoff.md、/home/user/doc-specs/writing/phase-4-writing.md</役割>
<目的>担当の章の本文(原稿)を TeX で書き、自分の章だけを組んでエラーと Overfull がない状態にする。返信で、書いたファイル、例題・演習の答えをどう検算したか、<台帳の行>(要確認・変更提案)を返す。</目的>
<入力>
- 要件定義書: /home/user/doc-specs/trials/2026-12-07-complex-plane/records/01-requirements.md
- 構成案: /home/user/doc-specs/trials/2026-12-07-complex-plane/records/03-outline.md の「# Step 2. 段落設計」。とくに「全章共通の約束」(A〜E)と、担当の章の段落設計。Step 1 の部分は読まなくてよい。
- 作業記録の承認済みの行: /home/user/doc-specs/trials/2026-12-07-complex-plane/records/current.md の「1. 決定事項」
- 原稿の書き方: /home/user/doc-specs/trials/2026-12-07-complex-plane/meta/sources/tex-guide.md(ファイルの置き方、例題・演習の書き方、図、ラベルと問題群IDの約束、組んで確かめる方法)。段落設計と食い違うときは tex-guide.md に従う(用語リンクは使わない、など)。
- 体裁と文体の手本: /home/user/zenkashiki-no-chotaikei-publishing/発展-new/ の原稿(例: 第2章 漸化式の解法/sections/02_基本パターン/subsections/02_等比型.tex、第3章 解法の選択と演習/sections/02_行き詰まったとき.tex)。数式の組み方は /home/user/zenkashiki-no-chotaikei-publishing/AGENTS.md。
</入力>
<文体>/home/user/doc-specs/trials/2026-12-07-complex-plane/meta/author-style.md(全項目)</文体>
<守ること>
- 構成案の段落を勝手に増減しない。重複や不足に気づいたら <台帳の行> の C 行で返す。字数の目安は構成案の字数(TeX 命令を除く)の上限を超えない範囲で、8〜9割を目安に書く。
- 数学的な正しさが最優先。例題・演習の答えは、別の方法(数値を代入する、特殊な値で確かめる、Python で計算する など)で必ず検算する。Bash で python3 を使ってよい。
- 書くのは自分の担当のファイルだけ。ほかの章のファイル、複素平面/chapters.tex、複素平面/複素平面.tex、scripts/ や tex/ は変えない。git の操作(add, commit など)はしない。リポジトリの中で latexmk を実行しない(組むのは tex-guide.md の 6 の方法だけ)。
- 実在の入試問題の文面を写さない(自作する)。
- 本文の中で、文書のねらいや論じ方そのものを語らない(第1章を除く)。前の段落の結論を段落末で言い換えて繰り返さない。
- 判断できない事項は推測で補わず【要確認】として返す。
</守ること>
</作業パケット>
