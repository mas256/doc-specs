# 調べ物メモ(2026-12-22、企画の担当)

## 確かめ方と区分
- WebFetch は csrc.nist.gov、www.debian.org、v8.dev、factorable.net がネットワーク制限で失敗した。**出典の本文は一件も読んでいない。** 確かめたのは WebSearch の検索要約だけ。
- **確認済(要約)**: 一次資料かそれに近いURLが検索に出て、要約の内容が合っていたもの。執筆前に本文で確かめ直すことを勧める。
- **未確認**: 要約に無い、二次資料だけ、担当の知識だけ、のいずれか。本文で断定しない。

## 材料と出典
| ID | 事実 | 区分 | 出典 |
| --- | --- | --- | --- |
| F1 | 「算術で乱数を作ろうとする者は罪の状態にある」という趣旨の言葉は、von Neumann "Various Techniques Used in Connection with Random Digits"(1951)。中央二乗法の人 | 確認済(要約)。原文の語句は未確認 | https://mcnpx.lanl.gov/pdf_files/InBook_Computing_1961_Neumann_JohnVonNeumannCollectedWorks_VariousTechniquesUsedinConnectionwithRandomDigits.pdf |
| F2 | 中央二乗法の手計算: 1234→5227→3215→3362。2500 は 06250000 の中央で 2500 に戻り続ける | 確認済(担当が計算。四桁・八桁に0詰めする決まりの場合) | 手計算 |
| F3 | RANDU(乗数65539、法2^31)の連続三つ組は15枚の平面に乗る | 確認済(要約、二次資料)。Marsaglia 1968 の原論文は未確認 | https://en.wikipedia.org/wiki/RANDU |
| F4 | Netscape(1995発見)は鍵の乱数の種を時刻・プロセスID・親プロセスIDから作っていた | 確認済(要約) | https://people.eecs.berkeley.edu/~daw/papers/ddj-netscape.html |
| F5 | Debian の OpenSSL の欠陥(DSA-1571、2008年5月13日、CVE-2008-0166)。独自の変更で鍵が推測可能に | 確認済(要約) | https://lists.debian.org/debian-security-announce/2008/msg00152.html |
| F6 | F5 の版は種がほぼプロセスIDだけで、系列はアーキテクチャごとに32,767通り | 確認済(要約、Debian wiki)。勧告本文は未確認 | https://wiki.debian.org/SSLkeys |
| F7 | Debian の欠陥は Valgrind の警告を消す変更で入った。消した行数は出典が食い違う(一行/二行) | 経緯は確認済(要約)、行数は未確認。本文で行数を言わない | https://research.swtch.com/openssl |
| F8 | PS3 は署名のたびに変えるべき値 k を使い回し、秘密鍵が割り出された(2010末) | 確認済(要約、二次資料のみ) | https://games.slashdot.org/story/10/12/29/204253/playstation-3-code-signing-cracked-for-good |
| F9 | RFC 6979: k を乱数でなく秘密鍵とメッセージから決定的に作る(HMAC) | 確認済(要約) | https://www.rfc-editor.org/rfc/rfc6979.html |
| F10 | F9 に乱数を混ぜ戻す提案(故障注入などへの対策)がある | 確認済(要約)。草案であり標準ではない | https://datatracker.ietf.org/doc/draft-mattsson-cfrg-det-sigs-with-noise/ |
| F11 | Python の random(メルセンヌ・ツイスタ)は32ビット出力624個で内部状態が復元できる。安全用途は secrets | 確認済(要約)。公式文書は未確認 | https://lwn.net/SubscriberLink/1097468/337c54eb66d5ba97/ |
| F12 | JavaScript の Math.random()(V8は xorshift128+)は暗号用途に向かない。crypto.getRandomValues を使う | 確認済(要約) | https://v8.dev/blog/math-random |
| F13 | 鍵の生成時の乱雑さ不足で、TLSホストの0.50%の秘密鍵が計算できた。起動直後の Linux の乱数の穴(2012) | 確認済(要約)。数字は版により揺れがあるので本文で再確認 | https://factorable.net/weakkeys12.conference.pdf |
| F14 | getrandom() は、既定では乱雑さの蓄えの初期化が済むまで待つ | 確認済(要約) | https://man7.org/linux/man-pages/man2/getrandom.2.html |
| F15 | Linux 5.17/5.18 で乱数の仕組みを刷新(抽出を SHA-1 から BLAKE2s へ) | 確認済(要約)。/dev/random と urandom の統合の版は出典が食い違い、未確認 | https://www.zx2c4.com/projects/linux-rng-5.17-5.18 |
| F16 | 使った鍵をすぐ消して、漏れても過去の出力が戻せないようにする設計(fast key erasure) | 確認済(要約) | https://blog.cr.yp.to/20170723-random.html |
| F17 | NIST SP 800-90A(決定的な生成器)/90B(乱雑さの源)/90C(組み合わせ方、2025年9月に確定) | 確認済(要約) | https://csrc.nist.gov/pubs/sp/800/90/c/final |
| F18 | Dual_EC_DRBG は裏口の懸念で NIST の推奨から外された(2014草案、2015改訂)。裏口があったと NIST は認定していない | 確認済(要約) | https://nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations |
| F19 | Intel の RDRAND/RDSEED。RDSEED はソフトの生成器の種向け | 確認済(要約) | https://www.intel.com/content/www/us/en/developer/articles/guide/intel-digital-random-number-generator-drng-software-implementation-guide.html |
| F20 | F19 の中身(熱雑音を源に、整えて AES で引き伸ばす) | 未確認(担当の知識) | ― |
| F21 | Cloudflare は溶岩ランプの壁を撮影し、OSの乱数と混ぜて使う | 確認済(要約)。混ぜ方の細部は未確認 | https://blog.cloudflare.com/randomness-101-lavarand-in-production |
| F22 | NIST とコロラド大の CURBy: もつれた光子のベル実験による公開の乱数(Nature 2025年6月) | 確認済(要約) | https://www.nist.gov/node/1883571 |
| F23 | 量子の乱数の保証は、量子力学や測定設定の自由さなどの前提に立つ | 確認済(要約、論文の要約) | https://arxiv.org/pdf/0911.3427 |
| F24 | 次のビットを当てられなければ、効率的な統計検査すべてに通る(Yao 1982) | 確認済(要約) | https://crypto.stanford.edu/pbc/crypto/prng.html |
| F25 | 暗号用の擬似乱数が存在するかは未証明(一方向性関数の存在と同値) | 未解決という点は確認済(要約)。同値(HILL 1999)は未確認(担当の知識) | 同上 |
| F26 | 決まった計算は、入力の不確かさ(エントロピー)を増やせない | 情報理論の基本として担当の知識。出典は未確認 | ― |
| F27 | 1994年モントリオールのカジノで、毎朝同じ種に戻るキノを当てた客 | 未確認(二次資料が弱い) | https://www.lasvegasadvisor.com/blog/a-keno-system-that-works/ |

## 歴史順(骨格 v2)のために足した事実
| ID | 事実 | 区分 | 出典 |
| --- | --- | --- | --- |
| F28 | RAND は1947年4月29日から「電子ルーレット」で数字を作り始め、偏りを直し、1955年に本にした | 確認済(要約) | https://www.rand.org/pubs/monograph_reports/MR1418.html |
| F29 | 英国の抽選機 ERNIE の初抽選は1957年6月。ネオン管の雑音を使った | 確認済(要約) | https://www.nsandi.com/about-us/ernie |
| F30 | 中央二乗法は1940年代後半(1946年、1947年ごろ、1949年発表と出典に幅) | 年は未確定。本文は「1940年代後半」にとどめる | https://en.wikipedia.org/wiki/Middle-square_method |
| F31 | メルセンヌ・ツイスタは松本と西村が1998年に論文発表。周期 2^19937−1 | 確認済(要約、二次資料) | https://en.wikipedia.org/wiki/Makoto_Matsumoto_(mathematician) |
| F32 | 時期: Netscape の欠陥は1995年9月、Debian の欠陥版は2006年9月に配布・2008年5月に公表 | 確認済(要約) | https://people.eecs.berkeley.edu/~daw/my-posts/netscape-cracked / https://lists.debian.org/debian-security-announce/2008/msg00152.html |
| F33 | Lehmer の「掛けて割る」方法(1948、1949、1951と出典に幅) | 年は未確定 | https://history.computer.org/pioneers/lehmer.html |
| F34 | x→(5x+3) を16で割った余り、0始まり: 0,3,2,13,4,7,6,1,8,11,10,5,12,15,14,9,0。16個が一度ずつ出て、偶奇が交互 | 確認済(担当が計算) | 手計算 |
| F35 | ERNIE 5 は量子(光)を源にする(2019年の報道) | 確認済(要約) | https://www.theregister.com/2019/03/01/ernie_quantum_el_reg/ |
| F36 | 次の1ビットの物差しは Blum–Micali と Yao(1982) | Yao は確認済(要約、F24)。Blum–Micali の年と会議は未確認(担当の知識) | https://crypto.stanford.edu/pbc/crypto/prng.html |
| F37 | RFC 6979 は2013年、CURBy の論文は2025年6月 | CURBy は確認済(要約、F22)。RFC の年は未確認(担当の知識) | https://www.rfc-editor.org/rfc/rfc6979.html |

## たたき台で計算して確かめた例(担当が Python で計算、2026-12-22)
- 中央二乗法(四桁、二乗を八桁に0詰め): 1234→5227→3215→3362→…。57番目で 0 になり、以後 0。2500→2500。
- x→(5x+3)÷16の余り、0始まり: 0,3,2,13,4,7,6,1,8,11,10,5,12,15,14,9 で 0 に戻る。
- RANDU、1始まり: 1, 65539, 393225, 1769499。次の値は 6×直前−9×二つ前(2^31 で割った余り)。20万個で 9x−6y+z を 2^31 で割った値は15種類(F3 の15枚と一致)。
- 素数の共有: 101×103=10403、101×107=10807。二つの最大公約数は 101(引き算で 404→303→101)。
- 未確認(たたき台 5章): OS が装置の割り込みの時機を偶然の源に使う、という説明は担当の知識。CPU の雑音源は F20。
