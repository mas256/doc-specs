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
- 用語リンク `\bookterm{key}{語}` は使わない(段落設計の C「各節の初出に付ける」は取り下げた。並行して書くとキーがずれるため。用語の章は第9章の担当が本文の見出しへの参照で作る)。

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

## 7. ラベルの約束(章をまたぐ参照のため。全担当共通)
章・節のラベルは次の表のとおりに付ける。ほかの章の節を参照するときも、この表のラベルを使う(自分の章だけを組むと、ほかの章への参照は未定義の警告になるが、それは問題ない)。項(subsection)以下や図・例題のラベルは各担当が自由に付けてよい(`節：3.4：…` のように節の番号を入れて一意にする)。

| 章ファイルの BOOK-FILE-ID | フォルダ/ファイル | 章ラベル | 節ラベル(順に) |
|---|---|---|---|
| ch1-main | `第1章 はじめに/はじめに.tex` | 章：はじめに | 節：本書について, 節：本書の構成と読み方, 節：記号と表記 |
| ch2-main | `第2章 複素数を平面に表す/複素数を平面に表す.tex` | 章：複素数を平面に表す | 節：複素数と点・ベクトル, 節：共役複素数と絶対値, 節：実数と純虚数の条件, 節：極形式と偏角 |
| ch3-main | `第3章 積は回転と拡大/積は回転と拡大.tex` | 章：積は回転と拡大 | 節：iを掛ける, 節：積と商の図形的意味, 節：点のまわりの回転, 節：ド・モアブルの定理, 節：n乗根と1のn乗根, 節：複素数の方程式を解く |
| ch4-main | `第4章 回転で図形を読む/回転で図形を読む.tex` | 章：回転で図形を読む | 節：距離と内分・外分, 節：角と回転, 節：平行・垂直・一直線上, 節：三角形の形, 節：内積・外積とベクトル |
| ch5-main | `第5章 共役と絶対値で式を読む/共役と絶対値で式を読む.tex` | 章：共役と絶対値で式を読む | 節：絶対値を外す, 節：単位円上の点, 節：円と直線の方程式, 節：アポロニウスの円, 節：軌跡と領域, 節：絶対値の最大・最小, 節：座標で解く場面 |
| ch6-main | `第6章 平面の変換/平面の変換.tex` | 章：平面の変換 | 節：一次式による変換, 節：1/zによる変換, 節：円・直線の像と反転, 節：z+1/zの像, 節：変換を繰り返す |
| ch7-main(+ ch7-s34) | `第7章 解法の選択と演習/解法の選択と演習.tex`(7.3・7.4 は `sections/応用と発展.tex`) | 章：解法の選択と演習 | 節：解法を選ぶ, 節：標準, 節：応用, 節：発展 |
| ch8-main | `第8章 背景と広がり/背景と広がり.tex` | 章：背景と広がり | 節：オイラーの公式, 節：代数学の基本定理(8.3「この先へ」は 8.2 の末尾に統合) |
| ch9-main | `第9章 用語と公式/用語と公式.tex` | 章：用語と公式 | 節：用語一覧, 節：公式のまとめ |

見出しに数式を入れるときは `\section{\texorpdfstring{$w=\frac{1}{z}$ による変換}{w=1/z による変換}}` のように、しおり用の文字列を添える。

## 8. 問題群IDの約束
例題は `ex-<章>-<節>-<通し番号>`(例: `ex-3-2-1`)。演習は 7.2 が `pr-std`、7.3 が `pr-app`、7.4 が `pr-adv`。ほかの章から演習を参照するときは `\bookproblemref{pr-app}{3}{応用問3}`。
