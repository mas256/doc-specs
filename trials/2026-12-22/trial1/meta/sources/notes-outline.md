# 調べ物メモ(骨格の段)

2026-12-22。特に断りがない限り、検索結果の要約で見ただけで、原典の本文とは照合していない。WebFetch はこの環境のネットワーク制限で失敗した(docs.python.org、mcnpx.lanl.gov、www.datamation.com、people.eecs.berkeley.edu、www.nsandi.com、www.rand.org、arxiv.org、factorable.net、lists.debian.org、www.nist.gov、en.wikipedia.org、www.popsci.com、pmc.ncbi.nlm.nih.gov、blog.cloudflare.com、words.filippo.io)。

N1〜N5 は `notes.md` の項目(上から順に N1 フォン・ノイマン、N2 ポーカー、N3 Netscape、N4 メルセンヌ・ツイスタ、N5 Linux)。

- S1 硬貨: https://arxiv.org/abs/2310.04153 / https://www.uva.nl/en/news/2023/heads-or-tails-pure-chance
- S2 RAND: https://www.rand.org/pubs/monograph_reports/MR1418.html
- S3 Debian: https://lists.debian.org/debian-security-announce/2008/msg00152.html / https://wiki.debian.org/SSLkeys
- S4 弱い鍵: https://factorable.net/weakkeys12.conference.pdf
- S5 Dual_EC: https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations
- S6 LavaRand: https://blog.cloudflare.com/randomness-101-lavarand-in-production
- S7 ERNIE: https://www.nsandi.com/about-us/ernie / https://collection.sciencemuseumgroup.org.uk/objects/co62675/gpo-ernie-i
- S8 Linux: https://words.filippo.io/linux-csprng/ / https://www.zx2c4.com/projects/linux-rng-5.17-5.18
- S9 ゲームの乱数調整: https://wiki.pokemonwiki.com/wiki/%E4%B9%B1%E6%95%B0%E8%AA%BF%E6%95%B4 / https://bulbapedia.bulbagarden.net/wiki/RNG
- S10 Hot Lotto: https://en.wikipedia.org/wiki/Hot_Lotto_fraud_scandal
- S11 シャッフル: https://www.popsci.com/technology/shuffle-play-history/
- S12 RANDU: https://en.wikipedia.org/wiki/RANDU (Marsaglia 1968, PNAS 61(1):25-28)
- S13 CURBy: https://www.nist.gov/node/1883571 (Kavuri et al., Nature 2025, DOI 10.1038/s41586-025-09054-3)
- S14 人の乱数生成: https://srri.umass.edu/sites/srri/files/FalkKonold1997/index.pdf / https://pmc.ncbi.nlm.nih.gov/articles/PMC5933241
- S15 キー当て: https://themagnet.substack.com/p/the-magnet-082-take-this-online-test
- S16 理論上の位置づけ: https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1351-3.pdf
- S17 RDRAND: https://datwww.mit.edu/bloom-picayune/crypto/148501
- S18 スロット機: https://www.schneier.com/blog/archives/2017/02/predicting_a_sl.html
- S19 Tippett: https://en.wikipedia.org/wiki/L._H._C._Tippett

## 自分で計算して確かめたこと(Python 3)
- 4桁の平方採中法(2乗を100で割り、下4桁を取る): 1234 は相異なる57個の末尾が 0。3792 は 3792 のまま。5735 は31個で周期4。
- RANDU(x1=1、係数65539、法2^31): x(n+2) ≡ 6x(n+1) − 9x(n) が先頭1,000項で成立。
- Python の random(MT19937)の32ビット出力624個から内部状態を復元し、続く10,000個が一致。
- 52! ≈ 8.07×10^67(約226ビット)。
