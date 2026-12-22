# 検証結果(2026-12-22、検証担当)
対象: records/04-draft-v1.md(原稿は書き換えていない)

## 読み方
- 出典の区分: 〔本文〕=curl で取得して本文を読んだ / 〔要約〕=WebSearch の検索要約だけ / 〔計算〕=python3 -I で再計算。
- rand.org、debian.org、berkeley.edu、rfc-editor.org、arxiv.org などはこの環境のネットワーク設定で本文を開けなかった。
- Wikipedia・MDN・man-pages(GitHub の写し)は二次資料か写し。

## 結果一覧
誤り 0件 / 未確認 2件 / 確認済 34件(うち直しを勧める点のあるもの 3件: #1, #34, #36)

| # | 章 | 事項 | 判定 | 補足・直し方 | 出典 |
|---|---|---|---|---|---|
| 1 | 1 | 次の数を読まれて暗号が破れた事件がある | 確認済(注意) | 本文で挙げる事件は、種の推測・使い捨ての数の使い回しが中心で、「次の数を読む」ものではない。「乱数を言い当てられたせいで」が合う | #18,#20,#26 の出典 |
| 2 | 1 | RAND: 1947年、電子ルーレット、電気のパルス、0〜9、百万個、1955年刊 | 確認済 | | 〔本文〕https://en.wikipedia.org/wiki/A_Million_Random_Digits_with_100,000_Normal_Deviates |
| 3 | 1 | 偏りが見つかり、装置の調整後も残り、数字を二つずつ足して下一桁を取った | 確認済 | 正確には、各カードの数字を前のカードの対応する数字と足して10で割った余り。原稿の書き方で可 | 〔要約〕https://www.rand.org/pubs/monograph_reports/MR1418.html 、〔本文〕同上 Wikipedia(偏りと加工) |
| 4 | 1 | コイン 60/40 → 0が52%、独立が前提(注1) | 確認済 | 0.36+0.16=0.52 | 〔計算〕 |
| 5 | 1 | ERNIE: 割増金つき債券、1957年6月初抽選、ネオン管の雑音 | 確認済 | 原文は neon diode を通る電子を数える(熱雑音) | 〔本文〕https://www.nsandi.com/about-us/ernie |
| 6 | 2 | 中央二乗法: 1940年代後半の von Neumann | 確認済 | 1949年の会議で説明 | 〔本文〕https://en.wikipedia.org/wiki/Middle-square_method |
| 7 | 2 | 1234→5227→3215→3362→3030、二乗の値、2500は固定、57番目で0 | 確認済 | 57番目は1234を1番目と数えた場合(56回目の計算) | 〔計算〕 |
| 8 | 2 | von Neumann の言葉(算術で乱数を作る人は罪の状態) | 確認済 | 英文は "Any(one) who considers arithmetical methods of producing random digits is, of course, in a state of sin."。訳と解釈、「速さは捨てがたい」も一致。原論文 PDF は開けず | 〔本文・二次〕上の Middle-square_method と https://en.wikipedia.org/wiki/John_von_Neumann 、〔要約〕https://mcnpx.lanl.gov/pdf_files/InBook_Computing_1961_Neumann_JohnVonNeumannCollectedWorks_VariousTechniquesUsedinConnectionwithRandomDigits.pdf |
| 9 | 2 | Lehmer の流れ(掛けて余り。足す形は混合型)、うまく選べば周期を保証 | 確認済 | Hull–Dobell の定理。a=5,c=3,m=16 は条件を満たす | 〔本文〕https://en.wikipedia.org/wiki/Linear_congruential_generator |
| 10 | 2 | 5x+3 mod 16 の列、17番目で0、偶奇が交互、種・疑似乱数の説明 | 確認済 | | 〔計算〕 |
| 11 | 3 | RANDU: 1960〜70年代、IBM の大型機の科学計算ライブラリ(SSP) | 確認済 | | 〔本文〕https://en.wikipedia.org/wiki/RANDU 、〔要約〕SSP について https://pdp-10.trailing-edge.com/decuslib10-02/01/43,50145/ssp.man.html |
| 12 | 3 | 65539、2147483648、1,65539,393225,1769499,7077969、6倍−9倍、15枚の面、注2 | 確認済(注意) | 値はすべて一致。20万個でも面は15枚。注意は「点を何万個も打つ」図が、各値を2147483648で割って0〜1の立方体にする前提という点だけ(直さなくても可) | 〔計算〕、〔本文〕RANDU(同上) |
| 13 | 3 | メルセンヌ・ツイスタ: 1998年、松本眞・西村拓士、周期2^19937−1、6000桁超、数百次元の均等分布 | 確認済 | 6002桁。論文は623次元均等分布(開発は1997年、論文は1998年) | 〔本文〕https://en.wikipedia.org/wiki/Mersenne_Twister 、〔計算〕 |
| 14 | 3 | Python の random はこの方式 | 確認済 | | 〔本文〕https://docs.python.org/3/library/random.html |
| 15 | 3 | 32ビット出力を続けて624個見れば状態を復元し先が読める(注3) | 確認済 | この言い方でよい。CPython の getrandbits(32) で復元し、開始位置0・100・357個目のいずれでも以後5000個が一致。条件(加工なし・丸ごと)は注3にある | 〔計算〕 |
| 16 | 4 | 次の1ビットの条件は1980年代初め、Yao・Blum–Micali、統計検査すべてに通る、存在は未証明(注4) | 確認済 | 「効率的な検査」に限る点も原稿どおり。原論文は開けず | 〔本文・二次〕https://en.wikipedia.org/wiki/Next-bit_test 、〔要約〕https://www.cs.bu.edu/~reyzin/teaching/cryptonotes/notes-3.pdf 、https://crypto.stanford.edu/pbc/crypto/prng.html |
| 17 | 4 | 同じ種なら同じ列。種が百通りなら列も百通り以下 | 確認済 | 関数の出力の種類は入力の種類を超えない | 再導出 |
| 18 | 4 | Netscape: 1995年9月、Goldberg と Wagner、非公開の作り方を解析、時刻と二つのプロセス番号 | 確認済 | | 〔本文・二次〕https://en.wikipedia.org/wiki/Random_number_generator_attack 、〔要約〕https://people.eecs.berkeley.edu/~daw/papers/ddj-netscape.html |
| 19 | 4 | 時刻が1秒まで絞れれば、百万分の1秒刻みで百万通り | 確認済 | 10^6。プロセス番号が分かる場合(注5) | 〔計算〕、〔要約〕同上 DDJ |
| 20 | 4 | 「二人が試した条件では、鍵は1分足らずで見つかることが多かった」(注5) | **未確認** | berkeley.edu などが開けず、要約にも一次資料の時間は出ない(二次の記事に「1分未満」がある程度)。この一文を削り、注5は「百万通り」の文に移すのが安全 | 〔要約〕同上 DDJ(時間の記載なし) |
| 21 | 4 | Debian: 2008年5月公表、Debian と派生 OS の OpenSSL、検査ツール(Valgrind)の警告を消す変更、種の偶然が壊れた | 確認済 | 2008年5月13日。変更を入れたのは Debian 側(原稿と矛盾なし) | 〔本文・二次〕https://en.wikipedia.org/wiki/OpenSSL 、Random_number_generator_attack(同上) |
| 22 | 4 | 欠陥版は2006年9月から | 確認済 | 0.9.8c-1、2006-09-17 | 〔要約〕https://wiki.debian.org/SSLkeys |
| 23 | 4 | プロセス番号は1〜32767、条件を決めると鍵は三万通りあまり | 確認済 | 条件には鍵の種類・長さのほか CPU の種類もある(「などの条件」で可) | 〔本文〕https://raw.githubusercontent.com/mkerrisk/man-pages/master/man5/proc.5 、〔要約〕https://wiki.debian.org/SSLkeys |
| 24 | 4 | 鍵の見た目は正常で通信も問題なく動いていた | **未確認** | そう述べる出典を確かめていない。長く気づかれなかったことからの推論。残すなら「見ただけでは分からないまま使われました」程度に | ― |
| 25 | 4 | 2012年の大量調査、原因は起動直後の偶然不足、キーボードのない組み込み機器、TLS ホストの0.50%、何百桁、RSA | 確認済 | | 〔本文〕https://factorable.net/weakkeys12.conference.pdf |
| 26 | 4 | 10403・10807 の引き算、共通の素数101、103と107、ユークリッドの互除法 | 確認済 | 404=4×101、10403−25×404=303、404−303=101 | 〔計算〕 |
| 27 | 5 | Linux は割り込みの時刻などを集め、CPU の乱数も混ぜ、まとめてかき混ぜて短い種にする。起動直後など定期的に継ぎ足す | 確認済(注意) | 事実は一致(BLAKE2s、RDSEED/RDRAND、約60秒ごと)。注6「示し合わせていないこと」の出典は開けず、再導出で確認(他の値を見られる出どころは結果を打ち消せる) | 〔本文〕https://raw.githubusercontent.com/torvalds/linux/master/drivers/char/random.c |
| 28 | 5 | Cloudflare: 溶岩ランプの壁を撮影し、サーバーの乱数の追加の源にする。出どころを複数にする理由 | 確認済 | | 〔本文〕https://blog.cloudflare.com/randomness-101-lavarand-in-production 、https://en.wikipedia.org/wiki/Lavarand |
| 29 | 5 | 256ビット → 2^256通り、78桁 | 確認済 | | 〔計算〕 |
| 30 | 5 | 乱数を作るたび内部の鍵を上書きし、過去の出力は戻せない | 確認済 | fast key erasure | 〔本文〕random.c(同上) |
| 31 | 5 | getrandom は準備ができるまで返さない。注7の secrets・getRandomValues・getrandom、random と Math.random は不向き | 確認済(注意) | 「ふつうの使い方」= flags を指定しない場合。直す必要なし | 〔本文〕https://raw.githubusercontent.com/mkerrisk/man-pages/master/man2/getrandom.2 、https://docs.python.org/3/library/secrets.html 、https://raw.githubusercontent.com/mdn/content/main/files/en-us/web/javascript/reference/global_objects/math/random/index.md 、.../web/api/crypto/getrandomvalues/index.md |
| 32 | 5 | PS3: 使い捨ての数の使い回し、2010年末に指摘、署名用の秘密鍵が割り出せる | 確認済 | fail0verflow、27C3 | 〔本文・二次〕https://en.wikipedia.org/wiki/PlayStation_3_homebrew |
| 33 | 5 | 模型: 46, 81 → 鍵7。注8(ECDSA は逆元などを含む) | 確認済 | 使い捨ての数は25で整合 | 〔計算〕、〔本文〕factorable 論文 2.2節(DSA の式) |
| 34 | 5 | RFC 6979: 秘密の鍵と文書から使い捨ての数を作る。同じ文書は同じ署名、違う文書は違う数 | 確認済 | 「失敗が入りこむ場所がない」は乱数の不調に限れば正しい。故障を起こさせる攻撃などは別にあるので、「乱数の不調が原因の失敗は」と限ると安全。「違う数」は実質的に確実という意味 | 〔要約〕https://www.rfc-editor.org/rfc/rfc6979.html 、https://datatracker.ietf.org/doc/draft-mattsson-cfrg-det-sigs-with-noise/ |
| 35 | 6 | ERNIE 5 は2019年、光の量子 | 確認済 | | 〔本文〕https://www.nsandi.com/about-us/ernie |
| 36 | 6 | CURBy: NIST とコロラド大、2025年、もつれた光子を離れた二か所で測る、古典では出ない相関で確かめる。注9 | 確認済 | 言い換え「前もって答えが書きこまれていたなら出ないはずの相関」は、注9の前提(信号のやり取りなし、測り方の選択の独立)と合わせれば妥当。ただし「 」付きは引用に見える。NIST の文言ではないので、かぎ括弧を外すか、筆者の言い換えと分かる形に | 〔本文〕https://www.nist.gov/node/1883571 |

※「確認済」36行のうち未確認2行(#20, #24)を除く34件。

## 事実以外で気づいた点
- 6章の三つの段は、熱の雑音など量子でない物理の偶然(RAND、ERNIE 1、割り込みの時刻)がどの段か書かれていない。次の段落の「真の乱数」の説明とあわせて、一言あると迷わない。
