# 調べ物メモ

2026-12-22 壁打ち中の下調べ。検索結果の要約で確かめた段階で、原典の本文との照合はまだ。本文に使うものは、執筆前に検証の担当が原典で確かめる。

- フォン・ノイマンの言葉(算術で乱数を作ろうとする者は罪を犯している、という趣旨)。"Various techniques used in connection with random digits", NBS Applied Mathematics Series 12, 1951, pp. 36-38。発言は1949年のシンポジウムとする資料がある。同じ論文で、自ら算術による方法(平方採中法)を論じている。
  - https://mcnpx.lanl.gov/pdf_files/InBook_Computing_1961_Neumann_JohnVonNeumannCollectedWorks_VariousTechniquesUsedinConnectionwithRandomDigits.pdf
  - https://en.wikipedia.org/wiki/Middle-square_method
- オンラインポーカーのシャッフル(1999年)。種が「その日の0時からのミリ秒数」で、1日に86,400,000通りしかなかった。時計を合わせて候補を絞り、札を当てられた。
  - https://www.datamation.com/applications/how-to-cheat-at-online-poker-a-study-in-software-security/
  - https://catless.ncl.ac.uk/risks/20/56
- Netscape(1995年発見、1996年1月に記事)。種が時刻、プロセスID、親プロセスIDから決まり、推測できた。
  - https://people.eecs.berkeley.edu/~daw/papers/ddj-netscape.html
- メルセンヌ・ツイスタ。32ビットの出力624個から内部状態を復元でき、以後の出力を予測できる。Python の random が使う。安全の用途には secrets を使う。公式文書は未確認。
  - https://github.com/fx5/not_random
  - https://lwn.net/SubscriberLink/1097468/63d60212ee6a2e98/
- Linux の乱数生成。集めた乱雑さを BLAKE2s で混ぜ、ChaCha20 で引き伸ばす。鍵はすぐ上書きし、過去の出力をさかのぼれないようにする。何を乱雑さの源にするかの詳細は未確認。
  - https://android.googlesource.com/kernel/common/+/51c421385e7a5a006c5ba80bfdfaaf60edb5a2c6/drivers/char/random.c
  - https://www.slideshare.net/slideshow/insidelinuxkernelrngpresentationsept132022pdf/256019371
