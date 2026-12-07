# 原稿の書き方(TeX)— 執筆・改稿の担当向け

原稿は mas256/zenkashiki-no-chotaikei-publishing の `複素平面/` に置く。手本は同リポジトリの `発展-new/`(『漸化式の超体系的解説』)。数式ルールは同リポジトリの `AGENTS.md` に従う。

## 1. ファイルの置き方
- 章ごとに1ファイル: `複素平面/第N章 章名/章名.tex`。長い章は `sections/` に節ファイルを分けてよい。
- 各ファイルの1行目に `% BOOK-FILE-ID: <一意のID>` を書く(英数字・`-`・`.`・`_`)。ID は `ch3-main`、`ch3-s2` のように章番号を入れる。親は `\BookImport{ID}` で子を読み込む。
- 章ファイルの形:
```tex
% BOOK-FILE-ID: ch3-main
\chapter{極形式と積の図形的意味}\label{章：極形式}
\begin{bookcolumns}
  \section{…}\label{節：…}
  …
\end{bookcolumns}
```
- ラベルは `章：…`、`節：…`、`図：…` の形(全角コロン)。参照は `\chapterref{章：…}`、`\sectionref{節：…}`(隣接していても番号と題を出すときは `\sectionref*`)。

## 2. 本文
- 句読点は「,」「.」。本文は常体。句読点の直後の薄い空白 `\,` は手で書かない(自動で入る)。
- インライン数式は `$…$`(自動で displaystyle になる)。独立した式は `\[ … \]` か `\begin{align*} … \end{align*}`。`$$` と番号付き数式環境(equation, align)は使わない。
- 分数は `\frac{}{}`。`/` で割り算を書かない。分数の中に分数があるときは外側も内側も `\cfrac`。
- 共役は `\overline{z}`、絶対値は `|z|`、偏角は `\arg z`、虚数単位は `i`。
- 要点の囲み:
```tex
\begin{bookpoint}
  \textbf{POINT}\par
  …(2〜3文)
\end{bookpoint}
```
- 小見出し(番号なし)は `\paragraphbf{見出し}`。定理名などの強調は `\textbf{}`。
- 脇道(高校範囲外の話など)は脚注 `\footnote{}` か、`\paragraphbf{脇道:…}` の小見出しで短く書く。
- 用語リンク `\bookterm{key}{語}` は使わない(用語の章は窓口があとで作り、必要ならそのときに入れる)。

## 3. 例題(本文中)
問題群IDは本全体で一意にする(`ex-3-1` のように章番号と通し番号)。小問がなければ enumerate なしで書く。
```tex
\bookpart{ex-3-1}{problem}
…問題文…

\bookpart{ex-3-1}{hint}
…方針(敬体で1〜3文)…

\bookpart{ex-3-1}{answer}
…答えだけ…

\bookpart{ex-3-1}{solution}
…解き方の全体…
```
小問があるときは、どの部分も同じ番号で
```tex
\bookpart{ex-3-2}{problem}
\begin{enumerate}[label=(\arabic*),parsep=3pt,format=\bookitems{ex-3-2}{problem}]
  \item …
  \item …
\end{enumerate}
```
とし、hint・answer・solution でも同じ数の `\item` を並べる(番号の欠け・食い違いはコンパイルエラーになる)。solution を enumerate にしないときは、本文で「(1)は…」と書けばよい。

## 4. 章末の演習
```tex
\section{演習}\label{節：第3章演習}
\subsubsection{問題}
\begin{enumerate}[label=\textbf{問\arabic*.},leftmargin=3.8em,format=\bookitems{pr-3}{problem}]
  \item …
\end{enumerate}
\subsubsection{方針}
\begin{enumerate}[label=\textbf{問\arabic*.},leftmargin=3.8em,format=\bookitems{pr-3}{hint}] … \end{enumerate}
\subsubsection{答え}
\begin{enumerate}[label=\textbf{問\arabic*.},leftmargin=3.8em,format=\bookitems{pr-3}{answer}] … \end{enumerate}
\subsubsection{解説}
\begin{enumerate}[label=\textbf{問\arabic*.},leftmargin=3.8em,format=\bookitems{pr-3}{solution}] … \end{enumerate}
```
問題への参照は `\bookproblemref{pr-3}{2}{問2}`。

## 5. 図(TikZ)
図はその章ファイルの先頭(`\chapter` の前)で `\newcommand` で定義し、本文で呼ぶ。名前は章ごとに一意にする(`\FigCIIIrot` のように章番号をローマ数字で入れる。コマンド名に数字は使えない)。
```tex
\newcommand{\FigCIIIrot}{\BookGraph{積は回転と拡大を表す}{
  \draw[->](-.3,0)--(4.5,0)node[right]{実軸};
  \draw[->](0,-.3)--(0,3.5)node[above]{虚軸};
  …
}}
```
`\BookGraph` は scale=0.8 で、2段組の1段(幅約8cm)に収める。図はおよそ横 5.5 以内(TikZ 単位)に描く。点の名前・角の記号は本文と合わせる。

## 6. 組んで確かめる
自分の章だけを、ほかの担当と衝突しない作業用フォルダで組む(リポジトリの中では latexmk を実行しない):
```bash
/tmp/claude-0/s/895711842626/scratchpad/bin/test-chapter.sh ch3-main
```
引数は章ファイルの BOOK-FILE-ID。エラーがあればログの該当箇所を表示して止まる。成功すると PDF の場所と Overfull 等の警告を表示する。Overfull \hbox が出た式は、等号の位置で改行する(`align*`)か、文を分ける。エラーと Overfull がなくなるまで直す。PDF を画像にして確かめるときは `pdftoppm -png -r 80 -f 1 -l 3 <pdf> <出力先>` を使い、Read で見る。
