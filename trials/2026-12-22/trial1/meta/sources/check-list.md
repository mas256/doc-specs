# 照合の一覧

2026-12-22。たたき台(03-sketch.md)で使う事実だけ。特記のない行は未照合。URL は公式・一次を優先したもので、開いて確かめてはいない。

| # | 確かめる内容 | 部分 | URL |
|---|---|---|---|
| 1 | 乱数を使う模擬実験(モンテカルロ法)に、フォン・ノイマンらが計算機で取り組んだ | 1,3 | https://mcnpx.lanl.gov/pdf_files/InBook_Computing_1961_Neumann_JohnVonNeumannCollectedWorks_VariousTechniquesUsedinConnectionwithRandomDigits.pdf |
| 2 | RAND は電子式の「ルーレット」を使い、1947年に100万桁を生成した。本の刊行は1955年 | 2 | https://www.rand.org/pubs/monograph_reports/MR1418.html |
| 3 | 装置の出力に統計的な偏りがあり、回路を調整し、桁の組を10を法として足して均した | 2 | 同上(序文) |
| 4 | ERNIE の最初の抽選は1957年。電子の雑音が源(熱雑音かネオン管かは出典で食い違う) | 2 | https://www.nsandi.com/about-us/ernie と https://collection.sciencemuseumgroup.org.uk/objects/co62675/gpo-ernie-i |
| 5 | ERNIE の出力は、政府の保険数理部門(GAD)が毎回、統計の検査をしている | 2 | https://www.nsandi.com/about-us/ernie |
| 6 | 偏った硬貨を2回投げ、表裏・裏表だけを使う方法は同じ論文にある(注) | 2 | #1 の URL |
| 7 | 引用: "Any one who considers arithmetical methods of producing random digits is, of course, in a state of sin." 掲載は1951年(NBS Applied Mathematics Series 12, pp.36-38) | 3 | #1 の URL |
| 8 | 同じ論文で、物理的な装置の数は再現できず計算の確かめ直しに不便だ、という趣旨を述べている(2-4 の根拠) | 2,3 | #1 の URL |
| 9 | 平方採中法は1234で57個目が0、3792は固定(自分の計算で確認済。方式の定義が原典と合うかを照合) | 3 | #1 の URL |
| 10 | RANDU は広く使われた(IBM の計算ライブラリ)。3つ組が15枚の面に並ぶ(漸化式は自分の計算で確認済) | 3 | https://doi.org/10.1073/pnas.61.1.25 と https://en.wikipedia.org/wiki/RANDU |
| 11 | メルセンヌ・ツイスタ(MT19937)の周期は2^19937−1で、統計的な性質がよい | 3 | http://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/emt.html |
| 12 | 32ビット出力624個から状態を復元できる(自分の計算で確認済) | 4 | 同上 |
| 13 | Python の random は MT を使い、安全の用途には secrets を使うよう書いている(注) | 4 | https://docs.python.org/3/library/random.html |
| 14 | 1999年、オンラインポーカー(ASF Software の方式、PlanetPoker などが使用)で、種は0時からのミリ秒、8,640万通り。手札2枚と公開3枚の5枚が分かれば全員の札が分かった | 4 | https://catless.ncl.ac.uk/risks/20/56 と https://www.datamation.com/applications/how-to-cheat-at-online-poker-a-study-in-software-security/ |
| 15 | 52! ≈ 8×10^67(自分の計算で確認済) | 4 | 不要 |
| 16 | Linux が揺らぎの源にするもの(割り込みの時刻、キーなどの入力、処理装置の乱数命令) | 5 | https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/char/random.c |
| 17 | BLAKE2s で混ぜ、ChaCha20 で出力し、鍵をすぐ上書きする。定期的に入れ直す | 5 | 同上 と https://www.zx2c4.com/projects/linux-rng-5.17-5.18 |
| 18 | Cloudflare は約100台の溶岩ランプを撮影し、他の源と混ぜて使う | 5 | https://blog.cloudflare.com/randomness-101-lavarand-in-production |
| 19 | 2012年の調査: 起動直後の乱雑さ不足が原因で、TLS の0.50%、SSH の0.03%の秘密鍵を復元できた。大半は組み込み機器 | 5 | https://factorable.net/weakkeys12.conference.pdf |
| 20 | 2025年の NIST などの装置(CURBy): 量子のもつれの測定(ベルテスト)で乱数を裏づける | 6 | https://doi.org/10.1038/s41586-025-09054-3 と https://www.nist.gov/node/1883571 |
| 21 | 安全な疑似乱数生成器の存在は、数学的に証明されていない | 6 | https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1351-3.pdf |
| 22 | 米国の標準の方式 Dual_EC_DRBG は裏口が疑われ、2014年4月に NIST が標準から外した | 6 | https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations |
