# 照合の結果

2026-12-22。対象は check-list.md の22項目と 03-sketch.md。

集計: 確認済 8(#5, 11, 12, 13, 14, 15, 20, 21)/ 一部だけ確認 7(#4, 9, 10, 16, 17, 18, 22)/ 誤り 1(#19)/ 未確認 6(#1, 2, 3, 6, 7, 8)。

許可の外で開けなかった先: ddw-g-web.lanl.gov(mcnpx.lanl.gov の転送先)、doi.org、www.rand.org、collection.sciencemuseumgroup.org.uk、git.kernel.org、www.cloudflare.com。
「検索の要約」と書いた内容は、原典を開いていないので根拠に数えない。

## 項目ごと

### #1 フォン・ノイマンらのモンテカルロ法 — 未確認
- 理由: 論文の PDF が許可外の ddw-g-web.lanl.gov へ転送される。
- 検索の要約では、書誌(Various Techniques Used in Connection with Random Digits、NBS Applied Mathematics Series 12, 1951, pp.36–38)は一致。「計算機で取り組んだ」こと自体は確かめていない。
- https://mcnpx.lanl.gov/pdf_files/InBook_Computing_1961_Neumann_JohnVonNeumannCollectedWorks_VariousTechniquesUsedinConnectionwithRandomDigits.pdf

### #2 RAND の100万桁 — 未確認
- 理由: www.rand.org が許可外。
- 検索の要約では、基本の表は1947年5〜6月に作成、本は1955年 The Free Press 刊(数と合うが、本文は未読)。
- https://www.rand.org/pubs/monograph_reports/MR1418.html

### #3 偏り・回路の調整・10を法とする足し合わせ — 未確認
- 理由: 同上。
- 検索の要約では、偏りが残ったことと、桁の組を10を法として足したことは出る。「回路を調整し」は要約にも出ない(むしろ、定期の電子的な点検は良好だったのに装置が劣化していたらしい、という内容)。序文を読めるまで「調整し」は書かないほうがよい。

### #4 ERNIE — 一部だけ確認
- 確認: 1957年。"Since 1 June 1957, winning Premium Bonds numbers have been produced by a machine named ERNIE"
- 雑音の源: NS&I の同じページが両方を書いている。"sensors counted the number of electrons passing through a neon diode" と "The method of using thermal noise to generate and collect random outputs"。出典どうしの食い違いとは言えない。
- 追加: 今の ERNIE 5 は熱雑音ではない。"using light rather than thermal noise to generate random numbers"
- 未確認: Science Museum の収蔵ページ(許可外)。
- https://www.nsandi.com/about-us/ernie

### #5 GAD の検査 — 確認済
- "Each month after the Premium Bonds numbers have been generated, they are sent securely to GAD who run a number of tests to identify whether the outputs are truly random"
- https://www.nsandi.com/about-us/ernie

### #6 偏った硬貨の方法 — 未確認
- 理由: #1 の論文を開けない。検索の要約では同じ論文にあるとされる。

### #7 "state of sin" の引用 — 未確認
- 理由: #1 の論文を開けない。検索の要約に、同じ文言と 1951年・NBS AMS 12・pp.36–38 が出るが、二次の引用。原文の一字ずつの照合はしていない。

### #8 物理装置は再現できず検算に不便 — 未確認
- 理由: 同上。検索の要約には、物理的な供給は計算には受け入れがたい、という趣旨が出るが、OCR の崩れた二次情報。

### #9 平方採中法 — 一部だけ確認
- 再計算: 1234, 5227, 3215, 3362, 3030, 1809, … 。1234 を1個目と数えると57個目が 0 で、以後 0 のまま。3792²=14379264 → 3792。
- 未確認: 方式の定義が原典と合うか(#1 を開けない)。

### #10 RANDU — 一部だけ確認
- 確認: "using RANDU for sampling a unit cube will only sample 15 parallel planes"、"As a result of the wide use of RANDU in the early 1970s"、"IBM's RANDU"。
- 再計算: V=65539V mod 2^31(種1)の3万項で x(k+2)−6x(k+1)+9x(k) は常に 2^31 の整数倍。その倍数は −5〜9 の15種類。
- 未確認: 「IBM の計算ライブラリ」(検索の要約では Scientific Subroutine Package。上のページには無い)。Marsaglia の PNAS 論文(doi.org が許可外)。
- https://en.wikipedia.org/wiki/RANDU

### #11 MT19937 の周期と性質 — 確認済
- "It is proved that the period is 2^19937-1, and 623-dimensional equidistribution property is assured."
- 同じサイト: "Mersenne Twister is basically for Monte-Carlo simulations - it is not cryptographically secure "as is"."
- https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/ewhat-is-mt.html 、 https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/emt.html (一覧の http は名前解決できず、https で取得)

### #12 624個から復元 — 確認済
- "from sufficiently long subsequence of the outputs, one can predict the rest of the outputs."(624 という数はこの文には無い)
- 再計算: Python の getrandbits(32) を624個取り、逆変換して状態を作ると、続く1万個が一致した(途中の位置から取り始めても一致)。
- https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/efaq.html

### #13 Python の random — 確認済
- "Python uses the Mersenne Twister as the core generator."、"completely unsuitable for cryptographic purposes."、"For security or cryptographic uses, see the secrets module."
- https://docs.python.org/3/library/random.html

### #14 1999年のオンラインポーカー — 確認済(書き方の条件は下)
- "seeds the random number generator with the number of milliseconds since midnight"(RISKS 20.56、1999-09-03)
- "There are a mere 86,400,000 milliseconds in a day."
- "our program takes as input the two cards that the cheating player is dealt, plus the first three community cards"
- "By synchronizing our program with the system clock on the server ... down to a number on the order of 200,000 possibilities."
- "We have only used our exploit against the demo casino."(実際の金を賭ける場では使っていない)。PlanetPoker などは "appear to use"。
- https://catless.ncl.ac.uk/risks/20/56 、 https://www.datamation.com/applications/how-to-cheat-at-online-poker-a-study-in-software-security/

### #15 52! — 確認済
- 再計算: 8.066×10^67(約 2^225.6)。

### #16 Linux の揺らぎの源 — 一部だけ確認
- 確認(5.17/5.18 の解説、2022-03-18): 割り込み("interrupt entropy accumulator")、入力機器と回転ディスク("input devices (such as mouses and keyboards) and rotational disk drives")、CPU の命令("uses RDSEED, if available, before falling back to RDRAND and eventually RDTSC")、サイクルカウンタの揺らぎ(ジッタ)。
- 未確認: random.c そのもの(git.kernel.org が許可外)。2022年より後の変更。
- https://www.zx2c4.com/projects/linux-rng-5.17-5.18/

### #17 BLAKE2s・ChaCha・鍵の上書き・入れ直し — 一部だけ確認
- 確認: "blake2s"、"the “crng” is our ChaCha-based pseudorandom number generator"、"use the first few to overwrite the key used by that stream cipher, to have forward security"、"we now start out reseeding at a minimum mark of 5 seconds, and then double that until we hit 5 minutes"。
- 未確認: 「ChaCha20」。ページは "ChaCha" としか書いていない。20 を書くには random.c などの確認が要る。
- https://www.zx2c4.com/projects/linux-rng-5.17-5.18/

### #18 Cloudflare の溶岩ランプ — 一部だけ確認
- 確認: "LavaRand is a system that uses lava lamps as a secondary source of randomness for our production servers."、"A video feed from the camera is fed into a CSPRNG"。
- 未確認: 「約100台」。指定のブログ2本に台数が無い。検索の要約では www.cloudflare.com の解説に "about 100" とあるが、許可外で開けない。台数を省くか「壁一面の」とする。
- https://blog.cloudflare.com/randomness-101-lavarand-in-production 、 https://blog.cloudflare.com/lavarand-in-production-the-nitty-gritty-technical-details/

### #19 2012年の調査 — 誤り(SSH の割合)
- "we are able to obtain RSA private keys for 0.50% of TLS hosts and 0.03% of SSH hosts, because their public keys shared nontrivial common factors due to entropy problems, and DSA private keys for 1.03% of SSH hosts, because of insufficient signature randomness."
- 正しくは: TLS は 0.50%(RSA)。SSH は RSA 0.03% と DSA 1.03% で、合わせて 1.06%("108,000 (1.06%) of the SSH hosts")。割合は鍵ではなくホストの割合。
- 原因と機器: "insufficient randomness"、"the vast majority appear to be headless or embedded devices"。起動直後の不足は Linux で確かめられた原因("a boot-time entropy hole")だが、DSA の分は署名時の乱数の不足で、全部を「起動直後に鍵を作った」にはまとめられない。
- https://factorable.net/weakkeys12.conference.pdf

### #20 CURBy — 確認済(NIST の発表。論文本体は未読)
- "the first random number generator that uses quantum entanglement to produce verifiable random numbers."、"Carrying out a quantum experiment called a Bell test"(2025-06-11)
- https://www.nist.gov/node/1883571 (doi.org は許可外)

### #21 安全な疑似乱数生成器の存在 — 確認済(2004年の文献の時点)
- 「計算量的に安全な疑似乱数生成器ではないかと予想される候補はいくつも提示されているが，その存在は厳密には未解決であり」(杉田洋、講究録1351、p.33。画像で確認)
- https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1351-3.pdf

### #22 Dual_EC_DRBG — 一部だけ確認
- 確認: 2014-04-21 の発表。"has removed a cryptographic algorithm from its draft guidance on random number generators."、"Some commenters expressed concerns that the algorithm contains a weakness that would allow attackers to figure out the secret cryptographic keys"。
- 正確には: この日に外したのは SP 800-90A 改訂の草案からで、意見募集中。併せて使うのをやめるよう勧めている。
- 未確認: 「裏口」という言葉と、その疑いの中身。このページには無い。
- https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations

## 03-sketch.md で直したほうがよい書き方

- 2-2「調整し」: 根拠が取れていない(#3)。
- 2-3 ERNIE: 電子の雑音は1957年の初代から4代目までの話。今の機械は光を使う。「作り」を過去の話にするか、一言添える。
- 2-4・3-1: フォン・ノイマンが装置を避けた理由と引用は原典未確認(#7, #8)。本文で本人の理由として書かない。「冗談めかして」も原典の文脈を読んでいない。2-4 の「表や装置は」のうち、「二度と同じ列にならない」は装置だけに当たる(表は同じ列を読み直せる)。
- 3-3「一つずつ見れば普通」: RANDU は種が奇数だと出る値がすべて奇数。「値の散らばりは一見普通」程度にする。
- 3-4「多くの検査を通る」: 確かめた文は周期と623次元の均等分布まで。「よく調べられている」などに弱めるか、別の出典を足す。
- 4-1「札の一部から残り全員の札が計算できる」: 強すぎる。条件は、切り方の手順が公開されていた、種がサーバーの時計(0時からのミリ秒)だった、時刻をおおよそ合わせられる、自分の手札2枚と場の最初の3枚が分かった後、の四つ。示したのは研究者の実演で、使ったのは遊び用の場だけ。「時計に合わせて候補を絞る」は注の候補だが、実時間で解ける理由なので本文に一言あるとよい。
- 4-2: 「32ビットの出力を丸ごと続けて」の条件は本文にも短く入れる。
- 5-1「処理装置の中の雑音」: 出典は「CPU の乱数命令」まで。雑音とは書いていない。
- 5-2: 「ChaCha20」は「ChaCha」までが確認済。(4) の鍵の書き換えは ChaCha 自身の出力で行い、新しい揺らぎの混ぜ込み(最長で5分おき、起動直後は短い間隔)とは別の動き。二つを分けて読めるようにする。
- 5-3「種を誰も知らないので当てられない」: 言い切りすぎ。6-2 と合わせ「当てられないと考えられている」。「一つの源が読まれても他が残る」は Linux の出典には無く、Cloudflare の混ぜ方の説明が根拠。
- 5-4: 「起動直後」は主な原因の一つ。DSA の署名の分もある(#19)。割合を注に書くなら SSH は合計 1.06%。
- 6-1「細かすぎて追えないからだとも言える」: 照合の対象外で根拠なし。
- 6-2「疑われて外された」: 出典が言うのは、弱点の懸念と信頼の欠如により草案から外した、まで。

## 追記: 窓口による追加の照合(2026-12-22)

論文(ddw-g-web.lanl.gov)は接続が切れ、sources.debian.org と www.cloudflare.com は自動の取得を断ったため、どれも原典は開けていない。次は、百科事典の記事の本文か検索結果の要約で確かめたもの(二次の資料)。

- #2、#3(RAND): 1947年に真空管の装置を作り、「電子のルーレット」と呼んだ。電気の揺らぎを1秒に1回測った。初めの出力に統計上の偏りがあり、合同式の計算で混ぜて直した。本は1955年刊。「回路を調整し」は根拠がないので書かない。— https://en.wikipedia.org/wiki/A_Million_Random_Digits_with_100,000_Normal_Deviates
- #7(フォン・ノイマン): 1949年の講演、1951年刊。引用文は "Anyone(1951年の版では Any one)who considers arithmetical methods of producing random digits is, of course, in a state of sin."。記事は「冗談を言った(quipped)」とし、「真の乱数というものはなく、作る手段があるだけで、厳密な算術の手続きはその手段ではない」と説明が続いたとする。— https://en.wikipedia.org/wiki/Middle-square_method
- #8: 「装置の数は再現できず、確かめ直せない」と本人が述べたことは、確かめられなかった。本人の理由としては書かない。確かめられたのは、カードから本物の乱数を読むより数百倍速いとしたこと(同上)。
- #9: 平方採中法の定義と、4桁の 3792 が動かないことは一致(同上)。
- #10(RANDU): IBM のもので、1970年代初めに広く使われた。種は奇数。15枚の面。— https://en.wikipedia.org/wiki/RANDU
- #11: メルセンヌ・ツイスタは Diehard などの検査を通るが、TestU01 の一部には落ちる。— https://en.wikipedia.org/wiki/Mersenne_Twister
- #17: Linux は 4.8 から ChaCha20 を使う。— https://en.wikipedia.org/wiki/Salsa20
- #18: 壁の溶岩ランプは約100台で、補助の源。— https://en.wikipedia.org/wiki/Lavarand
- #22: Dual_EC_DRBG は米国の標準に7年間入っており、NSA が裏口を仕込んだ可能性が公に指摘された。— https://en.wikipedia.org/wiki/Dual_EC_DRBG
- #1、#6 は未確認のまま。#1 は書かない。#6(偏った硬貨の方法)は、方法そのものは計算で確かめられるが、この論文にあるとは書かない。
