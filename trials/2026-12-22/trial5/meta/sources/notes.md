# 調べ物メモ(2026-12-22)

確かめた度合い: **本文** = 原文のテキストを取得して該当箇所を読んだ / **要約** = 検索結果や取得ツールの要約だけ / **未確認** = 確かめていない。
取得した原文は保存していない(第三者の文書のため、作業フォルダから消した)。URL から取り直せる。

## 本文を読んだもの

| # | 主張 | 出典 | 原文の短い引用 |
|---|---|---|---|
| 1 | Netscape 1.1 の乱数の種は時刻・プロセスID・親プロセスIDだけで決まった。同じ機械にアカウントがある攻撃者は、残るマイクロ秒100万通りを約25秒で調べられた | Goldberg & Wagner, Dr. Dobb's Journal 1996-01 https://people.eecs.berkeley.edu/~daw/papers/ddj-netscape.html | "only one million possible values ... takes about 25 seconds on an HP 712/80" |
| 2 | 同記事: CPUは決定的なので、計算手順だけで真の乱数は作れない | 同上 | "since CPUs are deterministic, it is impossible to algorithmically generate truly random numbers" |
| 3 | ネットポーカー(ASF社のシャッフル): 種は深夜0時からのミリ秒(8640万通り)。時計を合わせると約20万通り。手札2枚と場札3枚で以後の全カードが分かった | Arkin ほか(Datamation 再掲 1999) https://www.datamation.com/applications/how-to-cheat-at-online-poker-a-study-in-software-security/ | "on the order of 200,000 possibilities" / "52! (approximately 2^226)" |
| 4 | Debian の OpenSSL: Valgrind の警告を消す修正で乱数の材料集めがほぼ失われた。2008年5月に Luciano Bello が指摘 | Yilek ほか(2009) https://www.cs.utexas.edu/~hovav/dist/debiankey.pdf | "it eviscerated OpenSSL's entropy gathering" / "just 15 bits' worth of process ID entropy" |
| 5 | 同: 影響版は 2006-09-17 が最初。鍵は作り直しが必要 | DSA-1571 の文面(Launchpad に転載) https://bugs.launchpad.net/ubuntu/+source/openssl/+bug/229964 | "The first vulnerable version, 0.9.8c-1, was uploaded ... on 2006-09-17" |
| 6 | 同: 公開後も約6か月、調査した人気SSLサーバの約1.5%が弱い鍵 | Yilek ほか(上と同じ) | "Approximately 1.5% of those servers" |
| 7 | bx(Libbitcoin Explorer 3.x)は時刻32ビットを種にした MT19937 で財布の鍵を作り、盗難が起きた(2023)。候補は最大約43億 | https://milksad.info/disclosure.html (発見者の報告) | "seeded with only 32 bit of system time" / "about 4.29 billion attempts" |
| 8 | ネット上の TLS ホストの 0.50%、SSH の 0.03% で、乱数不足により素因数が共通になり RSA 秘密鍵が計算できた。一因は起動直後の Linux の乱数 | Heninger ほか "Mining Your Ps and Qs"(2012) https://factorable.net/weakkeys12.extended.pdf | "RSA private keys for 0.50% of TLS hosts" / "a boot-time entropy hole" |
| 9 | MT19937: 周期 2^19937−1、状態624語。そのままでは暗号用でなく、出力から現在の状態を推定できる | Matsumoto & Nishimura(1998) http://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/ARTICLES/mt.pdf | "one can easily guess the present state from a sufficiently large size of the output" |
| 10 | 作者のFAQ: 線形漸化式の列はどれも、十分長い部分列から残りを予測できる | http://www.math.sci.hiroshima-u.ac.jp/~m-mat/MT/efaq.html | "Mersenne Twister is not cryptographically secure." |
| 11 | Python の random は MT。安全の用途には使うなと文書にある | https://docs.python.org/3/library/random.html | "should not be used for security purposes" |
| 12 | 線形合同法などは初期状態が分かれば完全に予測でき、形によっては出力の短い一部から列が決まる(Stern 1987 を引用) | RFC 4086 https://www.rfc-editor.org/rfc/rfc4086.txt | "fully predictable if the initial state is known" |
| 13 | 偏ったコインから公平な0/1を作る von Neumann の方法(2回ずつ見て 00,11 を捨てる)。各回が独立という前提 | RFC 4086 4.2節 | "discard any 00 or 11 pairs" / "If alternate bits are from two correlated sources ... breaks down" |
| 14 | 「予測できない」の定義の源流: 出力の先頭 s ビットを見ても、次のビットを五分より有意に当てる効率のよい方法がない | Blum & Micali https://pages.cs.wisc.edu/~cs812-1/blum.micali82.pdf | "computationally infeasible to predict the s + 1st bit ... better than 50-50" |
| 15 | 同論文は、この生成器を仮定(離散対数の難しさ)のもとで示している | 同上(要旨) | "any efficient strategy for predicting the next output bit ... is easily transformable" |
| 16 | 後戻り耐性: ある時点の内部状態が漏れても、それ以前の出力は本物の乱数と区別できない | NIST SP 800-90A Rev.1 https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-90Ar1.pdf | "Backtracking resistance is provided relative to time T if ..." |
| 17 | 乱数源の根は、非決定的な「雑音源」 | NIST SP 800-90B | "The noise source is the root of security for the entropy source" |
| 18 | Linux: 多くの入力を1つのプールにハッシュし、それを鍵にストリーム暗号(ChaCha)で引き延ばす。鍵は定期的に更新。プールのハッシュは BLAKE2s。起動時・再鍵のときに CPU の RDSEED 等も混ぜる | 現行 master の drivers/char/random.c(取得日 2026-12-22) https://raw.githubusercontent.com/torvalds/linux/master/drivers/char/random.c | "handed as a key to a stream cipher that expands it indefinitely" |
| 19 | 同: 入力の例は割り込み・入力機器・ディスク・起動ローダ・ハードウェア乱数。機器固有の値(MACアドレス等)は混ぜるがエントロピーに数えない | 同上 | "does *not* credit any actual entropy" |
| 20 | 現行コードでは /dev/random も、初期化が済むまで待つだけで、その後は同じ生成器から返す | 同上 random_read_iter | `wait_for_random_bytes(); return get_random_bytes_user(iter);` |
| 21 | **食い違い**: man random(7) は「/dev/random はエントロピーが減ると止まる」と書く。現行コード(#20)と合わないので、本文では使わない | https://man7.org/linux/man-pages/man7/random.7.html | "If entropy too low, blocks" |
| 22 | Intel の DRNG: シリコン内の熱雑音を使う雑音源(約3GHz)→AES-CBC-MAC で凝縮→内蔵の擬似乱数生成器。命令は RDRAND と RDSEED | Intel DRNG Software Implementation Guide https://www.intel.com/content/www/us/en/developer/articles/guide/intel-digital-random-number-generator-drng-software-implementation-guide.html | "uses thermal noise within the silicon" |
| 23 | Cloudflare の LavaRand: ロビーの溶岩ランプの映像を生成器に入れ、サーバの**予備の**乱数源にする。元の案は SGI が1996年に特許 | https://blog.cloudflare.com/randomness-101-lavarand-in-production/ (2017) | "an extra source of randomness" / "Hopefully we'll never need it." |
| 24 | 同記事: 予測できない値は正しく混ぜれば、どれか1つより悪くならない(一般向けの説明。入力が独立という条件は別途要る) | 同上 | "at least as unpredictable as either of the inputs" |
| 25 | Dual_EC_DRBG: 定数 P と Q の関係(d)を知る者は、出力32バイトで内部状態を特定し以後を予測できる(実験は自分で作った Q で)。設計者が d を知るかは不明で、「NIST が意図的に仕込んだ」とは言っていない | Shumow & Ferguson(2007) https://rump2007.cr.yp.to/15-shumow.pdf | "We do not know how the point Q was chosen" / "WHAT WE ARE NOT SAYING: NIST intentionally put a back door" |
| 26 | TLS での悪用しやすさの実証研究。NIST の Q は関係が分からないので自前の Q で実験 | Checkoway ほか USENIX Security 2014 https://www.usenix.org/system/files/conference/usenixsecurity14/sec14-paper-checkoway.pdf | "we do not know the relationship between the NIST-specified points P and Q" |
| 27 | 2013年9月の報道を受け、NIST は Dual_EC の使用中止を勧告し、2014年に指針から外した | https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations | "In response to the lack of public confidence in the algorithm" |
| 28 | Bell の不等式の破れを使い、装置を信用せずに「事前に決まっていなかった」乱数を保証できる。実験では99%の信頼度で新しい42ビット(2010) | Pironio ほか https://arxiv.org/pdf/0911.3427 | "guarantees that 42 new random numbers are generated with 99% confidence" |
| 29 | 56量子ビットの量子計算機を使う「認証つき乱数」で71,313ビットのエントロピーを認証(攻撃者を限定し、追加の仮定のもとで。2025) | Liu ほか https://arxiv.org/pdf/2503.20498 | "under this restricted adversary and additional assumptions" |
| 30 | V8 の Math.random は xorshift128+ に変えたが、暗号には使えない | https://v8.dev/blog/math-random | "it is still not cryptographically secure" |
| 31 | Android の一部で、生成器の初期化不備によりビットコインの鍵などが弱くなった(2013) | https://android-developers.googleblog.com/2013/08/some-securerandom-thoughts.html | "improper initialization of the underlying PRNG" |

## 要約のみ(本文で使うなら一次資料で取り直す)

| 主張 | 出典 | 状況 |
|---|---|---|
| von Neumann(1951)「算術で乱数を作ろうとする者は、もちろん罪の状態にある」 | 原論文 "Various techniques used in connection with random digits"。文言は Wolfram と InformIT の引用を検索要約で確認 | LANL のPDFは接続リセット/403/503で読めず |
| Debian: 種がプロセスIDだけになり、アーキテクチャごとに32,767通り | https://wiki.debian.org/SSLkeys (取得ツールが原文を引用: "there were 32767 possible random number streams per architecture") | 直接の本文取得は自動アクセス確認の画面。取得ツールの引用のみ。二次寄りのまとめ(公式 wiki) |
| Marsaglia(1968): 乗算合同法の連続n個の組は、少数の超平面に並ぶ | PNAS 61:25 https://pmc.ncbi.nlm.nih.gov/articles/PMC285899/ (ページ画像で本文テキストなし)。同題の技術報告の要旨を検索要約で確認 | 平面の枚数の具体値は未確認 |
| Tipton(宝くじ関係者)が乱数生成器に特定の日だけ予測できるコードを足した | 裁判資料を報じた The Gazette https://www.thegazette.com/?p=55537 ほか | 州最高裁の判決文は未読。有罪の範囲も要確認(時効で一部破棄との要約) |
| RAND『100万乱数表』(1955): 電子ルーレットの偏りを、桁を足して10で割った余りをとる後処理でならした | RAND の前書きと二次資料の検索要約 | 本文は画像PDFで未読 |
| Yao(1982): 次のビットが当てられなければ、効率のよいどんな統計検定にも通る | 講義ノート類の検索要約 | 原論文は未読 |

## 未確認

* RANDU の3個組が15枚の平面に並ぶ、という数(記憶)。
* MT の状態復元が「32ビット出力624個ちょうど」でできること。根拠は状態が624語(#9, #10)と調律変換が可逆であること(#9)からの推論で、復元の実行はしていない。
* カジノのキノ(モントリオール, 1994)で種が固定だった話、PS3 の署名で乱数が定数だった話: 一次資料を探していない。
* 放射性崩壊や量子光学の製品・NIST の乱数ビーコンの現状: 調べていない。
* Windows・macOS の生成器の組み立て: Windows は ProcessPrng の文書にプロセッサごとの生成器とあることだけ確認。
* 「悪意ある乱数源が他の入力を盗み見れば、混ぜた結果を操れる」(D. J. Bernstein 2014): 記事の取得に失敗(502)。

## 追記: 歴史順の骨格(v2)の年代(2026-12-22)

### 本文を読んだもの

| # | 主張 | 出典 | 原文の短い引用 |
|---|---|---|---|
| 32 | ERNIE は1957年6月1日から当せん番号を作った | NS&I "All about ERNIE" https://www.nsandi.com/about-us/ernie | "Since 1 June 1957" |
| 33 | 初代 ERNIE はネオン管(ダイオード)を通る電子の数を数えた(熱雑音)。2系統を組み合わせた。ERNIE 5 は光を使う | 同上 | "sensors counted the number of electrons passing through a neon diode" |
| 34 | Lehmer は1949年9月の Harvard のシンポジウムで(記録集は1951年刊)、23倍して10^8+1で割った余りをとる方法を示した。周期5,882,352。ENIAC なら毎秒5000桁の見積もり | 記録集 pp.141- https://archive.decromancer.ca/bitsavers.org/pdf/harvard/Proceedings_of_a_Second_Symposium_on_Large-Scale_Digital_Calculating_Machinery_Sep49.pdf | "periodic of period 5882352" |
| 35 | 同論文の擬似乱数列の説明(根Bに直結) | 同上 | "each term is unpredictable to the uninitiated and whose digits pass a certain number of tests" |
| 36 | 同論文は中央二乗法を、0が並んで短く循環に落ちるので勧めないとする | 同上 | "cannot be recommended as a source of random digits" |
| 37 | Ferranti の計算機には乱数命令 /W があり、次の状態が現在の状態で決まるという原則がそこで破れる | チューリングの手引き 9.5節(R. S. Thau による書き起こし) http://www.panix.com/~rst/turing.pdf | "the principle that the state of the machine at one completion signal determines the state at the next is abandoned" |
| 38 | チューリングは1950年の論文でも「乱数要素のある計算機」に触れた | Turing, Mind 1950 https://www.cs.princeton.edu/courses/archive/fall23/cos109/turingpaper.pdf | "digital computer with a random element" |
| 39 | Linux の乱数ドライバは Ts'o が1994-95年に書き、1.3.30(1995年9-10月頃)で入った | patch-1.3.30 https://www.funet.fi/pub/Linux/kernel/v1.3/patch-html/patch-1.3.30/linux_drivers_char_random.c.html / LKML 1995-10-10 https://lkml.iu.edu/hypermail/linux/kernel/9510/0281.html | "Version 0.92, last modified 21-Sep-95" / "Copyright Theodore Ts'o, 1994, 1995" |
| 40 | OpenBSD の arc4random は 2.1 が初出 | https://man.openbsd.org/arc4random.3 | "first appeared in OpenBSD 2.1" |

Netscape(1996-01、#1)、MT(1998、#9)、Debian(2006-2008、#4-5)、似た鍵(2012、#8)、Dual_EC(2007、2014、#25, #27)、Bell(2010、#28)、LavaRand(2017、#23)は上の表のとおり。

### 要約のみ

| 主張 | 状況 |
|---|---|
| Tippett の乱数表は1927年刊。国勢調査の報告から約4万桁 | 検索要約(Wikipedia ほか)。桁数は資料で表し方が違う |
| Kendall と Babington Smith は回転円盤の装置で10万桁(1938-39) | 検索要約 |
| RAND の電子ルーレットは1947年に数表づくりを始め、1955年に刊行 | 検索要約(#上の表と同じ) |
| Yao の仕事は1982年 | 検索要約。原論文は未読。Blum–Micali も1982年の学会発表、論文誌は1984年という情報は要約 |
| SP 800-90 の初版は2006年6月で Dual_EC を含む | 検索要約(Wikipedia) |
| Netscape の攻撃は1995年に公表された | 未確認に近い。確かめたのは1996-01の記事のみ |
| RDRAND は2012年の Ivy Bridge から | 検索要約 |
| チューリングの依頼で雑音源の命令が付いた。出力は偏り、プログラムの再現ができず使われなくなった | 検索要約(Petzold のブログ)。手引き(#37)に雑音源の語は見つけていない |

### 未確認

* 中央二乗法を von Neumann が考えた年(1946頃)。骨格の「1946頃」は記憶。
* Intel が1999年頃のチップセットにハードウェア乱数を載せた話。
* Linux 4.8(2016)で ChaCha に替えた時期。現行が ChaCha なのは #18 で確認。

## 追記: 執筆の段の確認(2026-12-22)

### 本文を読んで確かめた

| # | 主張 | 出典 | 原文の短い引用 |
|---|---|---|---|
| 41 | 中央二乗法はフォン・ノイマンとメトロポリスによる方法で、ENIACですでに使われていた | #34 と同じ記録集(Lehmer) | "A method already in use on the ENIAC, due to von Neumann and Metropolis" |
| 42 | Lehmer: 表を作って配る話ではなく、機械が高速に生み、必要なときに門を開けて取る理想。8桁は1億個しかなく、規則で作れば周期になる→擬似乱数 | 同上 | "not one of producing a table of random digits to be published and used by others" |
| 43 | Yao: 擬似乱数生成器は少数の本物の乱数ビットを受け取り、決定的に長い列を出す。効率のよいどの統計検定にも通るものを perfect とする(定理3) | https://www.di.ens.fr/users/phan/secuproofs/yao82.pdf (走査画像、pp.84-85を閲覧) | "takes some true random bits and generates deterministically a much longer sequence" |
| 44 | 次ビット検定に通ること⇔効率のよい全統計検定に通ること(Yaoの定理)は、Blum–Micali 論文誌版の紹介による(Yaoの原文では該当箇所を見ていない) | #14 と同じ | "passes the next-bit-test if and only if it passes all polynomial-size statistical tests" |
| 45 | 古典的な系は原理上は決定論的に記述でき、知らないから乱数に見える。量子論は本質的にランダム。実験は約1m離した2原子。量子論・非干渉・装置と無関係な入力の乱数を仮定(乱数の拡張) | #28 と同じ | "there is no such thing as true randomness in the classical world" |
| 46 | ERNIE: 開発の監督は Colossus の設計者 Tommy Flowers。各番号は2本のダイオードの組合せ。最初の抽選は3日。現在は政府保険数理部が毎月検定(ポーカー検定を含む)。ERNIE 5 は光子 | #32 と同じ | "three days to complete" |
| 47 | 52枚の順列≈2^226。種32ビット。Randomize() は深夜0時からのミリ秒。時計合わせで約20万通り、5枚で特定 | #3 と同じ | "five cards from the deck to be known" |
| 48 | SP 800-90 は2006年に Dual_EC を含めて採用 | #26 と同じ | "(NIST) Special Publication 80090 in 2006" |
| 49 | Tippett(1927)は41,600桁、1925年の国勢調査報告から(**一次資料ではなく研究者の総説**。本文では未使用) | L'Ecuyer "History of uniform random number generation" WSC 2017 https://www.informs-sim.org/wsc17papers/includes/files/016.pdf | "published the first table, with 41,600 'random' digits taken from a 1925 census report" |

### 自分で実行して確かめた

* 5x+3 mod 16(種7): 6,1,8,11,10,5,12,15,14,…、周期16。逆算は 13(x−3) mod 16。
* 4桁の中央二乗法: 1234 は56回目で0。3792 は固定点。
* 65539 mod 2^31(種1): x(n+2)−6x(n+1)+9x(n) は常に 2^31 の倍数で、商は −5〜9 の15通り。
* Python の random: 連続する32ビット出力624個から状態を復元し、以後10万個が一致(「未確認」の MT 状態復元を解消)。
* 2^19937−1 は6002桁。23 mod 100000001 の周期は5,882,352。
* 検算スクリプト: `calc/check.py`

### 確かめられず、本文から落とした

* Tippett の一次資料、RAND の本の前書き(rand.org は403、DTIC の RAND 関係の報告 AD0603808 も403)、Marsaglia(1968)の本文(PNAS・Europe PMC は403)、von Neumann の「罪の状態」(LANL は503)。
* 上の取得の途中で、ウェブの保存版などをまとめて取りに行くコマンドが自動モードの判定で拒否された。以後、拒否された取得先は別の手段でも取っていない。

## 追記: 改稿の段の確認(2026-12-23)

### 本文を読んで確かめた

| # | 主張 | 出典 | 原文の短い引用 |
|---|---|---|---|
| 50 | NS&Iの「ポーカー検定」は、続けて出た文字の組に4つ同じ・3つ同じ・2組・1組・全部違うが何回出るかを見る | NS&I "All about ERNIE" https://www.nsandi.com/about-us/ernie | "four identical characters, three of a kind, two pairs, one pair and all different" |
| 51 | RANDU(e=31, a=2^16+3)は IBM 360 で使われていた。三つ組は u_i=6u_{i−1}−9u_{i−2} を満たし、面は16枚以内。Marsaglia(1968)は線形合同法の点が限られた枚数の超平面に乗ることを示した(**二次の総説**) | L'Ecuyer, WSC 2017(#49と同じ) | "used on the IBM 360 systems at the time" / "always covered by at most (s!m)1/s parallel hyperplanes" |
| 52 | Tippett(1927)の表(#49)。参考文献欄の書名は Random Sampling Numbers(Cambridge University Press) | 同上 | "or even a book filled up with only random digits!" |
| 53 | ベル実験の測り方を選ぶには入力の乱数が要り、乱数を増やす仕組み。局所的な記述では I ≤ 2。一様な入力では入力を差し引いた正味は増えず、偏った入力で試行が十分多いと正味で増える | Pironio ほか(#28と同じ) | "a small private random seed is expanded into a longer private random string" |
| 54 | Shumow–Ferguson の実験は32バイト(=256ビット)の出力で内部状態を特定 | #25 と同じ | "32 bytes of output was sufficient" |

### 二次資料の引用で確かめた

| # | 主張 | 出典 | 原文の短い引用 |
|---|---|---|---|
| 55 | Ferranti の乱数命令は雑音源から数を作った。出力はあまりでたらめでなく、再現できないため使われなくなった | C. Petzold のブログ(M. Campbell-Kelly 1980 を引用。原論文は未読) https://ftp.charlespetzold.com/blog/2007/12/Computers-Randomness-Alan-Turing.html | "an instruction to generate a random number from a noise source was provided" |

チューリングの手引き 9.5節の例題は「20区画歩くまでに出発点へ戻る確率」("before walking twenty blocks")。5×13=65≡1 (mod 16)、13×(6−3)=39≡7 は手計算。

## 追記: 通読後の確認(2026-12-23)

| # | 主張 | 出典 | 原文の短い引用 |
|---|---|---|---|
| 56 | Blum–Micali の生成器は x, f(x), …, f^c(x) を先に作り、右から左へ各要素から1ビットずつ出力する(本文を読んだ) | #14 と同じ(定理2の証明) | "from right to left (!), extract one bit from each element" |
| 57 | ベル実験は n=3,016回(入力は毎回2ビット、一様)。42ビットは入力を条件にした新しい分。元手を上回って大きく増える領域には届いていない(本文を読んだ) | #28 と同じ | "does not reach the catalysis regime" |
| 58 | Dual_EC の P と Q を作る者は d=log_Q P を知っていると想定できる。2013年9月の報道は NSA が意図的に裏口を設計した可能性を示す(本文を読んだ。報道そのものは未読) | #26 と同じ(Checkoway ほか) | "NSA may have deliberately engineered Dual EC with a back door" |
