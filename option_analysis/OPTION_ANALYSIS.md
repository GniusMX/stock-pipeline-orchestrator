# ベンザイテンシステム オプション分析（参考・判定には使いません）

取得 日本時間 2026-12-02 04:51（米国 12/01 14:51）・銘柄 SMH SOXX SOXL SOXS QQQ TQQQ SQQQ

## 結論の一覧

<table>
<thead><tr><th nowrap>銘柄</th><th nowrap>建玉の偏り</th><th nowrap>σ（前日比）</th></tr></thead>
<tbody>
<tr><td nowrap>SMH<br>467.99</td><td nowrap>プットに偏り</td><td nowrap>プット 1.5σ<br>前日→プット1.6σ</td></tr>
<tr><td nowrap>SOXX<br>145.25</td><td nowrap>ほぼ半々</td><td nowrap>記録待ち</td></tr>
<tr><td nowrap>SOXL<br>45.98</td><td nowrap>ほぼ半々</td><td nowrap>記録待ち</td></tr>
<tr><td nowrap>SOXS<br>41.06</td><td nowrap>コールが多い</td><td nowrap>記録待ち</td></tr>
<tr><td nowrap>QQQ<br>669.77</td><td nowrap>いつも並み</td><td nowrap>コール 0.5σ<br>前日→コール0.1σ</td></tr>
<tr><td nowrap>TQQQ<br>53.12</td><td nowrap>コールが多い</td><td nowrap>記録待ち</td></tr>
<tr><td nowrap>SQQQ<br>41.88</td><td nowrap>コールが多い</td><td nowrap>記録待ち</td></tr>
</tbody>
</table>

## 道筋の要約（上と下の関門）

<table>
<thead><tr><th nowrap>銘柄・ガンマ</th><th nowrap>上の関門</th><th nowrap>下の関門</th></tr></thead>
<tbody>
<tr><td nowrap><b>SMH</b> 467.99<br>ガンマ マイナス<br>（ゼロ 480）</td><td nowrap>480◇→500▲→550▲</td><td nowrap>400▼→330▼</td></tr>
<tr><td nowrap><b>SOXX</b> 145.25<br>ガンマ 境目 144〜147</td><td nowrap>145◇→170▲</td><td nowrap>110▼→100▼</td></tr>
<tr><td nowrap><b>SOXL</b> 45.98<br>ガンマ プラス<br>（ゼロ 37.2）</td><td nowrap>50▲(37%消)→60▲</td><td nowrap>40▼→37.2◇</td></tr>
<tr><td nowrap><b>SOXS</b> 41.06<br>ガンマ プラス<br>（ゼロ 39.3）</td><td nowrap>50▲(35%消)→60▲(36%消)</td><td nowrap>39.3◇→30▼</td></tr>
<tr><td nowrap><b>QQQ</b> 669.77<br>ガンマ 境目 661〜675</td><td nowrap>700▲→720▲</td><td nowrap>668◇→600▼→550▼</td></tr>
<tr><td nowrap><b>TQQQ</b> 53.12<br>ガンマ プラス<br>（ゼロ 45.1）</td><td nowrap>60▲→70▲</td><td nowrap>45.0◇→40▼→30▼</td></tr>
<tr><td nowrap><b>SQQQ</b> 41.88<br>ガンマ プラス<br>（ゼロ 34.2）</td><td nowrap>50▲→55▲</td><td nowrap>34.2◇→30▼</td></tr>
</tbody>
</table>

◇ ゼロガンマ（超える・割るとガンマの符号が変わる）・▲ コールの壁（最大と次の壁）・▼ プットの壁（最大と次の支え）。（○%消）は、その壁の建玉のうち次の満期で消える割合（3割以上のとき）。境目は、ゼロガンマの推定の幅の中にいること。各銘柄の『道筋』に詳しい表。


## 大口の賭け（ヘッジファンドなどの大口の向き・推定）

<table>
<thead><tr><th nowrap>銘柄・向き・強さ</th><th nowrap>主な賭け</th></tr></thead>
<tbody>
<tr><td nowrap><b>SMH</b> 原指数<br>はっきりせず</td><td nowrap>2/19 750P買 $3.4M<br>12/18 440P売 $2.7M</td></tr>
<tr><td nowrap><b>SOXX</b> 原指数<br>はっきりせず</td><td nowrap>2/19 240P買 $10M<br>1/15 130P売 $5.4M</td></tr>
<tr><td nowrap><b>SOXL</b> レバ3倍<br>はっきりせず</td><td nowrap>12/4 45C買 $4.8M<br>12/4 44C売 $2.3M</td></tr>
<tr><td nowrap><b>SOXS</b> 逆レバ3倍<br>ブル 🐂 小<br>→原指数 ベア 🐻</td><td nowrap>1/8 56.5P売 $2.9M<br>1/8 54P売 $2.1M</td></tr>
<tr><td nowrap><b>QQQ</b> 原指数<br>ブル 🐂 中</td><td nowrap>12/31 715C買 $22M<br>12/18 675C買 $12M</td></tr>
<tr><td nowrap><b>TQQQ</b> レバ3倍<br>はっきりせず</td><td nowrap>12/18 50C売 $0.8M<br>3/19 60C買 $0.7M</td></tr>
<tr><td nowrap><b>SQQQ</b> 逆レバ3倍<br>ベア 🐻 小<br>→原指数 ブル 🐂</td><td nowrap>3/19 50C買 $0.3M<br>1/15 40C売 $0.3M</td></tr>
</tbody>
</table>

向きは、大口（その日の代金の多い上位10契約。深い ITM を除く）ごとに買い・売りを推定し、コール買い・プット売り＝ブル（上げ）、コール売り・プット買い＝ベア（下げ）としてデルタ換算で足した差。強さは、その差がその ETF の1日の売買代金の何% か（1% 未満 小・3% 未満 中・10% 未満 大・それ以上 特大。記録が20回たまったら、過去の記録の中の順位）。主な賭けは代金の多い順（買＝買い、売＝売り）。深い ITM は向きの合計に入れていません。

## レバ系 vs 原指数

<table>
<thead><tr><th nowrap>群</th><th nowrap>半導体</th><th nowrap>ナスダック100</th></tr></thead>
<tbody>
<tr><td nowrap>原指数</td><td nowrap>はっきりせず<br>−33.0百万ドル<br>SMH＋SOXX</td><td nowrap>ブル 🐂 中<br>+10.9億ドル<br>QQQ</td></tr>
<tr><td nowrap>レバ系</td><td nowrap>はっきりせず<br>−63.0百万ドル<br>SOXL＋SOXS</td><td nowrap>はっきりせず<br>+5.2百万ドル<br>TQQQ＋SQQQ</td></tr>
<tr><td nowrap>見立て</td><td nowrap>はっきりせず</td><td nowrap>はっきりせず</td></tr>
</tbody>
</table>

レバ系は原指数の向きに直した額（SOXL・TQQQ は ×3、SOXS・SQQQ は ×−3。SOXS のコール買い＝半導体へのベア）。強さは、原指数に直した1日の売買代金に対する割合。レバ系のオプションは個人の売買が多く、原指数（SMH・SOXX・QQQ）は機関の守り（ヘッジ）が多いとされる。 IV（30日）: SMH 45%・SOXX 51%・SOXL 146%・SOXS 157%・QQQ 23%・TQQQ 69%・SQQQ 72%。


## 価格の換算（レバ系と原指数の壁を、原指数の動きにそろえる）

**半導体**（原指数の動きにそろえた価格。太字がその銘柄の壁）

<table>
<thead><tr><th nowrap>原指数</th><th nowrap>SMH</th><th nowrap>SOXX</th><th nowrap>SOXL</th><th nowrap>SOXS</th></tr></thead>
<tbody>
<tr><td nowrap>◎+17.8%</td><td nowrap><b>550▲</b></td><td nowrap><b>170▲</b></td><td nowrap>70.1</td><td nowrap><b>20▼</b></td></tr>
<tr><td nowrap>+10.5%<br>12/18</td><td nowrap>517</td><td nowrap>160</td><td nowrap><b>60▲</b></td><td nowrap>28.2</td></tr>
<tr><td nowrap>◎+2.0%</td><td nowrap><b>500▲◇</b></td><td nowrap><b>140▲▼◇</b></td><td nowrap><b>40▲▼</b></td><td nowrap><b>40▼◇</b></td></tr>
<tr><td nowrap>−6.8%</td><td nowrap>436</td><td nowrap>135</td><td nowrap><b>37.2◇</b></td><td nowrap>50.8</td></tr>
<tr><td nowrap>◎−14.3%</td><td nowrap><b>400▼</b></td><td nowrap>125</td><td nowrap><b>25▼</b></td><td nowrap><b>60▲</b></td></tr>
<tr><td nowrap>−24.3%<br>1/15</td><td nowrap>354</td><td nowrap><b>110▼</b></td><td nowrap>18.3</td><td nowrap>77.2</td></tr>
</tbody>
</table>

**ナスダック100**（原指数の動きにそろえた価格。太字がその銘柄の壁）

<table>
<thead><tr><th nowrap>原指数</th><th nowrap>QQQ</th><th nowrap>TQQQ</th><th nowrap>SQQQ</th></tr></thead>
<tbody>
<tr><td nowrap>◎+10.0%</td><td nowrap>737</td><td nowrap><b>70▲</b></td><td nowrap><b>30▼</b></td></tr>
<tr><td nowrap>◎+7.3%<br>12/18</td><td nowrap><b>720▲</b></td><td nowrap>65.3</td><td nowrap><b>34.2◇</b></td></tr>
<tr><td nowrap>◎+4.5%<br>12/18</td><td nowrap><b>700▲</b></td><td nowrap><b>60▲</b></td><td nowrap>36.2</td></tr>
<tr><td nowrap>◎−0.7%</td><td nowrap><b>650▲▼◇</b></td><td nowrap><b>50▼</b></td><td nowrap><b>40▼</b></td></tr>
<tr><td nowrap>◎−8.3%</td><td nowrap><b>600▼</b></td><td nowrap><b>40▼◇</b></td><td nowrap><b>55▲</b></td></tr>
<tr><td nowrap>◎−17.5%</td><td nowrap><b>550▼</b></td><td nowrap><b>30▼</b></td><td nowrap>72.4</td></tr>
</tbody>
</table>

換算: レバ ETF の価格 ＝ 原指数の動きの倍率乗 × 日々の倍率の調整による目減り（SOXL・TQQQ は 3倍、SOXS・SQQQ は −3倍。SMH と SOXX は 1倍とみる）。目減りは、レバの IV30 ÷ 倍率を原指数の変動の大きさとし、その壁の主な満期（原指数の欄の日付）までの日数で計算（変動が IV より小さければ、目減りも小さい）。途中の値動きの道筋で実際の値はずれる。▲ コールの壁・▼ プットの壁・◇ ゼロガンマ（その銘柄の。SOXS・SQQQ のコールの壁は、原指数では下げの側）。◎ は、2つ以上の銘柄の壁が原指数の動きで ±1.5% 以内（レバ ETF の壁は、目減りの見積もりのぶれの半分だけ広げる）に重なる価格。


**大きな建玉**（行使価格（株価からの距離）・平常比）

印の見方（★・☆）:

<table>
<thead><tr><th nowrap>印</th><th nowrap>意味</th></tr></thead>
<tbody>
<tr><td nowrap>★</td><td nowrap>いつもより、<br>はっきりこちら側に偏っている<br>（1σ 以上）。<br>この側の壁に注目</td></tr>
<tr><td nowrap>☆</td><td nowrap>偏りは小さい<br>（1σ 未満か、<br>記録が足りない）。<br>数の多い側に参考で付ける</td></tr>
<tr><td nowrap>印なし</td><td nowrap>反対側の大きな建玉</td></tr>
</tbody>
</table>

☆は『今の数が多い側』、σは『いつもと比べてどちらに寄ったか』なので、☆の側と σ の向きが逆になることがあります。

<table>
<thead><tr><th nowrap>銘柄・側</th><th nowrap>行使価格</th><th nowrap>枚数/金額</th></tr></thead>
<tbody>
<tr><td nowrap>SMH<br>プット★</td><td nowrap>400 (−14.5%)<br>330 (−29.5%)<br>350 (−25.2%)</td><td nowrap>0.98/2.6<br>1.4▲/0.07<br>2.0▲▲/0.84</td></tr>
<tr><td nowrap>SMH<br>コール</td><td nowrap>500 (+6.8%)<br>550 (+17.5%)<br>520 (+11.1%)</td><td nowrap>1.3/11.2▲<br>1.1▲/2.6<br>1.5▲/2.4</td></tr>
<tr><td nowrap>SOXX<br>プット</td><td nowrap>110 (−24.3%)<br>120 (−17.4%)<br>125 (−13.9%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SOXX<br>コール☆</td><td nowrap>145 (−0.2%)<br>170 (+17.0%)<br>183.33 (+26.2%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SOXL<br>プット</td><td nowrap>40 (−13.0%)<br>35 (−23.9%)<br>50 (+8.7%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SOXL<br>コール☆</td><td nowrap>40 (−13.0%)<br>50 (+8.7%)<br>55 (+19.6%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SOXS<br>プット</td><td nowrap>30 (−26.9%)<br>40 (−2.6%)<br>50 (+21.8%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SOXS<br>コール☆</td><td nowrap>50 (+21.8%)<br>40 (−2.6%)<br>48 (+16.9%)</td><td nowrap>—</td></tr>
<tr><td nowrap>QQQ<br>プット☆</td><td nowrap>600 (−10.4%)<br>550 (−17.9%)<br>650 (−3.0%)</td><td nowrap>0.99/0.31▼<br>1.2▲/0.15▼<br>1.1▲/1.0</td></tr>
<tr><td nowrap>QQQ<br>コール</td><td nowrap>700 (+4.5%)<br>680 (+1.5%)<br>720 (+7.5%)</td><td nowrap>1.1▲/6.0▲<br>1.2▲▲/11.9▲▲<br>1.1▲▲/1.3</td></tr>
<tr><td nowrap>TQQQ<br>プット</td><td nowrap>40 (−24.7%)<br>50 (−5.9%)<br>45 (−15.3%)</td><td nowrap>—</td></tr>
<tr><td nowrap>TQQQ<br>コール☆</td><td nowrap>60 (+13.0%)<br>50 (−5.9%)<br>65 (+22.4%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SQQQ<br>プット</td><td nowrap>30 (−28.4%)<br>40 (−4.5%)<br>32 (−23.6%)</td><td nowrap>—</td></tr>
<tr><td nowrap>SQQQ<br>コール☆</td><td nowrap>50 (+19.4%)<br>35 (−16.4%)<br>45 (+7.4%)</td><td nowrap>—</td></tr>
</tbody>
</table>

σ は、いつも（①の毎日の記録）と比べた偏りの大きさと、偏っている側です（1σ 以上で偏り、2σ 以上で大きな偏り）。『前日から』は、前日の記録からどちら側へ何σ動いたか。行使価格の横は株価からの距離。『枚数/金額』は、その建玉の枚数と入っているお金（建玉 × 値段 × 100）が、過去30日の同じ側の平常の何倍か（▲▲ 30日で最多・▲ 多い・▼ 少ない・▼▼ 30日で最少）。図と詳しい表は各銘柄の【結論】、言葉の意味は最後の『見方』。

## SMH　467.99

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>いつもよりプット</b><br><b>（売る権利）側に偏っている</b><br>（プット 64%・コール 36%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>プット側に 1.5σ</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>プット側へ 1.6σ</b><br>（11/30 コール側に 0.1σ<br>（プット÷コール 1.27）<br>→ 今 プット側に 1.5σ<br>（1.78））</td></tr>
<tr><td nowrap>大きなプット★</td><td nowrap>400 (−14.5%) 0.98/2.6<br>330 (−29.5%) 1.4▲/0.07<br>350 (−25.2%) 2.0▲▲/0.84</td></tr>
<tr><td nowrap>大きなコール</td><td nowrap>500 (+6.8%) 1.3/11.2▲<br>550 (+17.5%) 1.1▲/2.6<br>520 (+11.1%) 1.5▲/2.4</td></tr>
</tbody>
</table>

- σ: いつも（10/9〜11/30 の 28日）のプット÷コールは平均 1.30、今は 1.78。記録が60日たまるまでは目安。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（偏っている側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>400</b> OTM</td><td nowrap>64,872 (<b>0.98</b>)</td><td nowrap>37.4M (<b>2.6</b>)</td></tr>
<tr><td nowrap><b>330</b> OTM</td><td nowrap>56,211 (<b>1.4▲</b>)</td><td nowrap>0.95M (<b>0.07</b>)</td></tr>
<tr><td nowrap><b>350</b> OTM</td><td nowrap>51,876<br>(<b>2.0▲▲</b>)</td><td nowrap>12.2M (<b>0.84</b>)</td></tr>
<tr><td nowrap><b>335</b> OTM</td><td nowrap>43,948<br>(<b>1.8▲▲</b>)</td><td nowrap>0.72M (<b>0.05▼</b>)</td></tr>
<tr><td nowrap><b>340</b> OTM</td><td nowrap>36,890<br>(<b>1.5▲▲</b>)</td><td nowrap>0.66M (<b>0.05▼</b>)</td></tr>
</tbody>
</table>

- 平常（11/6〜11/30 の 16日、うち 10日は値段を推定）の中央値: 枚数 1番目 66,439枚・2番目 40,732枚・3番目 26,096枚・4番目 24,748枚・5番目 23,920枚。金額 14.5Mドル（大きなプット 80本）。30日分の記録がたまるまでは目安。
- プットの建玉の合計（45日以内・株価の ±30%）: 613,162枚＝平常の1.2倍 ▲。

**コールの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>500</b> OTM</td><td nowrap>31,387 (<b>1.3</b>)</td><td nowrap>25.4M (<b>11.2▲</b>)</td></tr>
<tr><td nowrap><b>550</b> OTM</td><td nowrap>22,178 (<b>1.1▲</b>)</td><td nowrap>5.86M (<b>2.6</b>)</td></tr>
<tr><td nowrap><b>520</b> OTM</td><td nowrap>21,248 (<b>1.5▲</b>)</td><td nowrap>5.36M (<b>2.4</b>)</td></tr>
<tr><td nowrap><b>525</b> OTM</td><td nowrap>15,980 (<b>1.4▲</b>)</td><td nowrap>9.19M (<b>4.0▲</b>)</td></tr>
<tr><td nowrap><b>600</b> OTM</td><td nowrap>13,738 (<b>1.3▲</b>)</td><td nowrap>0.64M (<b>0.28▼</b>)</td></tr>
</tbody>
</table>

- 平常（11/6〜11/30 の 16日、うち 10日は値段を推定）の中央値: 枚数 1番目 23,352枚・2番目 19,531枚・3番目 14,652枚・4番目 11,600枚・5番目 10,470枚。金額 2.28Mドル（大きなコール 80本）。30日分の記録がたまるまでは目安。
- コールの建玉の合計（45日以内・株価の ±30%）: 318,606枚＝平常の1.3倍 ▲。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（偏っている側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>400</b> (−14.5%)</td><td nowrap>64,872 (11%)</td><td nowrap>1/15 $7.58</td></tr>
<tr><td nowrap><b>330</b> (−29.5%)</td><td nowrap>56,211 (9%)</td><td nowrap>12/4 $0.07</td></tr>
<tr><td nowrap><b>350</b> (−25.2%)</td><td nowrap>51,876 (8%)</td><td nowrap>1/15 $2.73</td></tr>
<tr><td nowrap><b>335</b> (−28.4%)</td><td nowrap>43,948 (7%)</td><td nowrap>12/4 $0.04</td></tr>
<tr><td nowrap><b>340</b> (−27.3%)</td><td nowrap>36,890 (6%)</td><td nowrap>12/2 $0.07</td></tr>
</tbody>
</table>

**コールの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>500</b> (+6.8%)</td><td nowrap>31,387 (10%)</td><td nowrap>12/18 $7.28</td></tr>
<tr><td nowrap><b>550</b> (+17.5%)</td><td nowrap>22,178 (7%)</td><td nowrap>1/15 $4.30</td></tr>
<tr><td nowrap><b>520</b> (+11.1%)</td><td nowrap>21,248 (7%)</td><td nowrap>12/4 $0.09</td></tr>
<tr><td nowrap><b>525</b> (+12.2%)</td><td nowrap>15,980 (5%)</td><td nowrap>1/15 $8.57</td></tr>
<tr><td nowrap><b>600</b> (+28.2%)</td><td nowrap>13,738 (4%)</td><td nowrap>12/18 $0.10</td></tr>
</tbody>
</table>

### オプションの配置（図）

![SMH のオプションの配置](SMH_options_chart.svg)

- 今の株価でのガンマの合計は**マイナス**（−83百万ドル／1%）、ゼロガンマは **480.06**（+2.6%）。推定の幅 475.26〜484.86。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/2 の満期で消える分（濃い色が残る分）。点線は 12/2 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 1/15 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 467.99 は、ゼロガンマ 480（推定の幅 475〜485）の**下（マイナス）**。値動きが大きくなりやすい。12/2 の満期の後のゼロガンマは 488（+4.3%）。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>コールの壁・次の壁</td><td nowrap><b>550</b> (+17.5%)</td><td nowrap>建玉 22,178・<br>12/2 の満期には無い・<br>1/15 に 52%</td></tr>
<tr><td nowrap>平らになる</td><td nowrap><b>527</b> (+12.7%)</td><td nowrap>ここより上は、<br>上げてもディーラーのガンマがほとんど増えない。<br>壁の力が弱まり、<br>ニュートラルに近い</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>520</b> (+11.1%)</td><td nowrap>建玉 21,248・<br>12/2 の満期には無い・<br>12/4 に 54%</td></tr>
<tr><td nowrap>コールの壁（最大）・ガンマ最大（コール）</td><td nowrap><b>500</b> (+6.8%)</td><td nowrap>建玉 31,387・<br>12/2 で 7% 消える・<br>12/18 に 36%</td></tr>
<tr><td nowrap>ゼロガンマ</td><td nowrap><b>480.06</b> (+2.6%)</td><td nowrap>超えるとガンマはプラス<br>（値動きが小さくなりやすい）。<br>推定の幅 475〜485</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>467.99</b></td><td nowrap>ガンマ マイナス</td></tr>
<tr><td nowrap>プットの壁（最大）・ガンマ最大（プット）</td><td nowrap><b>400</b> (−14.5%)</td><td nowrap>建玉 64,872・<br>12/2 の満期には無い・<br>1/15 に 64%</td></tr>
<tr><td nowrap>ガンマの谷・プットの壁</td><td nowrap><b>350</b> (−25.2%)</td><td nowrap>マイナスが最も深い。<br>下げが加速しやすい中心。<br>建玉 51,876・<br>12/2 の満期には無い・<br>1/15 に 81%</td></tr>
<tr><td nowrap>プットの壁・次の支え</td><td nowrap><b>330</b> (−29.5%)</td><td nowrap>建玉 56,211・<br>12/2 の満期には無い・<br>12/4 に 92%</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: ゼロガンマ 480（+2.6%）を上に超えると、ガンマはプラスになり、値動きが小さくなりやすい。最大のコールの壁 **500**（+6.8%。12/2 で 7% 消える・12/18 に 36%）で止まりやすい。超えれば次の壁 **550**（+17.5%）。527（+12.7%）より上はガンマがほぼ平らで、壁の力が弱まる（ニュートラルに近い）。
- はね返された場合: ゼロガンマ 480 の手前で止まって下げると、ガンマはマイナスのままで、値動きが大きくなりやすい（ガンマの谷は 347）。下の支えは **400**→**350**→**330**。
- 次の満期（12/2）までの想定の幅は ±2.5%（456〜480）。最大のコールの壁 500 は幅の外・最大のプットの壁 400 は幅の外。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/2 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>550C</b> (+17.5%)</td><td nowrap>22,178</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 52%</td></tr>
<tr><td nowrap><b>520C</b> (+11.1%)</td><td nowrap>21,248</td><td nowrap><b>0%</b>（残る玉）<br>12/4 に 54%</td></tr>
<tr><td nowrap><b>500C</b> (+6.8%)</td><td nowrap>31,387</td><td nowrap><b>7%</b>（残る玉）<br>12/18 に 36%</td></tr>
<tr><td nowrap><b>400P</b> (−14.5%)</td><td nowrap>64,872</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 64%</td></tr>
<tr><td nowrap><b>350P</b> (−25.2%)</td><td nowrap>51,876</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 81%</td></tr>
<tr><td nowrap><b>330P</b> (−29.5%)</td><td nowrap>56,211</td><td nowrap><b>0%</b>（残る玉）<br>12/4 に 92%</td></tr>
</tbody>
</table>

- 12/2 の満期の後に残る最大の壁: プットの壁 400（今と同じ）・コールの壁 500（今と同じ）。
- 主な満期（12/2 を除いて、ガンマが最大の契約 1/15 400P の満期）: 1/15。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>400P</b>★ (−14.5%)</td><td nowrap>建玉 +4,105（今 64,872）<br>3/19 向き不明 3,364枚 $5.7M</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>410P</b> (−12.4%)</td><td nowrap>建玉 +2,862（今 14,362）<br>2/19 向き不明 1,938枚 $3.0M</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>440P</b> (−6.0%)</td><td nowrap>建玉 +2,345（今 9,062）<br>12/18 売 2,868枚 $2.7M</td><td nowrap>下の防御線の建設・<br>増強<br>（プット売り）</td></tr>
<tr><td nowrap><b>570C</b> (+21.8%)</td><td nowrap>建玉 +87（今 7,643）<br>2/19 買 3,993枚 $2.7M</td><td nowrap>上げの的<br>（コール買い）</td></tr>
<tr><td nowrap><b>330P</b>★ (−29.5%)</td><td nowrap>建玉 +51,417（今 56,211）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>335P</b> (−28.4%)</td><td nowrap>建玉 +40,163（今 43,948）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**はっきりしない**（ブルとベアが拮抗（差は合計の 11%））

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **−12.5百万ドル**（ブル側 +51.9百万ドル・ベア側 −64.4百万ドル）。代金はブル側 5.4百万ドル・ベア側 12.4百万ドル。1日の売買代金 62.6億ドル（20日の平均）
- 大口が見ている価格: 下値の防御線（プット売り） **440**（−6.0%）・上値の重し（コール売り） **465**（−0.6%）・上げの的（コール買い） **570**（+21.8%）・下げの的（プット買い） **450**（−3.8%）
- 深い ITM の大口（合計に入れない）: 3本・代金 88.8百万ドル（12/18 645P売・12/18 540P買・12/18 620P売）。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。そのまま賭けとみると −1.0億ドル 分

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>3/19 400P<br>−14.5%<br>建玉 14,467</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$5.7M<br>3,364枚<br>Δ —<br>IV 45%</td></tr>
<tr><td nowrap>2/19 750P<br>+60.3%<br>建玉 0</td><td nowrap><b>買い寄り</b><br><b>（IV +29.8pt）</b><br>下げへの賭け・<br>守り（ITM）</td><td nowrap>$3.4M<br>110枚<br>Δ −$1.9M<br>IV 109%</td></tr>
<tr><td nowrap>2/19 410P<br>−12.4%<br>建玉 399</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$3.0M<br>1,938枚<br>Δ —<br>IV 46%</td></tr>
<tr><td nowrap>12/18 440P<br>−6.0%<br>建玉 4,084</td><td nowrap><b>売り</b><br>下値の防御線</td><td nowrap>$2.7M<br>2,868枚<br>Δ +$37M<br>IV 52%</td></tr>
<tr><td nowrap>2/19 570C<br>+21.8%<br>建玉 6,811</td><td nowrap><b>買い寄り</b><br>上げへの賭け</td><td nowrap>$2.7M<br>3,993枚<br>Δ +$15M<br>IV 39%</td></tr>
<tr><td nowrap>12/18 430P<br>−8.1%<br>建玉 6,538</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$2.5M<br>3,451枚<br>Δ —<br>IV 54%</td></tr>
<tr><td nowrap>1/15 450C<br>−3.8%<br>建玉 1,382</td><td nowrap><b>売り寄り</b><br>上値の重し<br>（ITM）</td><td nowrap>$2.4M<br>620枚<br>Δ −$9.1M<br>IV 45%</td></tr>
<tr><td nowrap>3/19 465C<br>−0.6%<br>建玉 145</td><td nowrap><b>売り</b><br>上値の重し</td><td nowrap>$2.4M<br>507枚<br>Δ −$13M<br>IV 45%</td></tr>
<tr><td nowrap>3/19 500C<br>+6.8%<br>建玉 4,376</td><td nowrap><b>売り</b><br>上値の重し</td><td nowrap>$2.2M<br>709枚<br>Δ −$14M<br>IV 43%</td></tr>
<tr><td nowrap>12/18 450P<br>−3.8%<br>建玉 12,114</td><td nowrap><b>買い</b><br>下げへの賭け・<br>守り<br>組の片側かも</td><td nowrap>$2.0M<br>1,611枚<br>Δ −$26M<br>IV 51%</td></tr>
<tr><td nowrap>12/18 645P<br>+37.8%<br>建玉 0</td><td nowrap><b>売り寄り</b><br><b>（IV −18.0pt）</b><br>深い ITM の売り</td><td nowrap>$38M<br>2,125枚<br>Δ +$49M<br>IV 63%</td></tr>
<tr><td nowrap>12/18 540P<br>+15.4%<br>建玉 5,789</td><td nowrap><b>買い</b><br>深い ITM の買い</td><td nowrap>$30M<br>4,141枚<br>Δ −$183M<br>IV 41%</td></tr>
<tr><td nowrap>12/18 620P<br>+32.5%<br>建玉 0</td><td nowrap><b>売り寄り</b><br><b>（IV −12.3pt）</b><br>深い ITM の売り</td><td nowrap>$21M<br>1,371枚<br>Δ +$31M<br>IV 62%</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 62%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **400**（−14.5%）・350（−25.2%）・330（−29.5%）。上の重さの候補 **500**（+6.8%）・520（+11.1%）・550（+17.5%）。次の満期（12/2・1日）の想定の幅 ±2.5%（456.41〜479.56）。ガンマはマイナス側（ゼロガンマ 480.06）→ 値動きが大きくなりやすい。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>400</td><td nowrap>−14.5%</td><td nowrap>64,872</td><td nowrap>11%</td></tr>
<tr><td nowrap>350</td><td nowrap>−25.2%</td><td nowrap>51,876</td><td nowrap>8%</td></tr>
<tr><td nowrap>340</td><td nowrap>−27.3%</td><td nowrap>36,890</td><td nowrap>6%</td></tr>
<tr><td nowrap>335</td><td nowrap>−28.4%</td><td nowrap>43,948</td><td nowrap>7%</td></tr>
<tr><td nowrap>330</td><td nowrap>−29.5%</td><td nowrap>56,211</td><td nowrap>9%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>500</td><td nowrap>+6.8%</td><td nowrap>31,387</td><td nowrap>10%</td></tr>
<tr><td nowrap>520</td><td nowrap>+11.1%</td><td nowrap>21,248</td><td nowrap>7%</td></tr>
<tr><td nowrap>525</td><td nowrap>+12.2%</td><td nowrap>15,980</td><td nowrap>5%</td></tr>
<tr><td nowrap>550</td><td nowrap>+17.5%</td><td nowrap>22,178</td><td nowrap>7%</td></tr>
<tr><td nowrap>600</td><td nowrap>+28.2%</td><td nowrap>13,738</td><td nowrap>4%</td></tr>
</tbody>
</table>

**次の満期 12/2（1日）**: プットの壁 340（−27.3%）・コールの壁 470（+0.4%）・最大の痛み 437.5（−6.5%）・想定の幅 ±2.5%

アウト・オブ・ザ・マネーに払われた代金: プット 31.7百万ドル・コール 20.1百万ドル（プットの割合 61%）

**建玉の増減**（①の日次の記録の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>330P</td><td nowrap>−29.5%</td><td nowrap>+51,417</td><td nowrap>1,696.8百万ドル</td></tr>
<tr><td nowrap>335P</td><td nowrap>−28.4%</td><td nowrap>+40,163</td><td nowrap>1,345.5百万ドル</td></tr>
<tr><td nowrap>340P</td><td nowrap>−27.3%</td><td nowrap>+33,117</td><td nowrap>1,126.0百万ドル</td></tr>
<tr><td nowrap>585P</td><td nowrap>+25.0%</td><td nowrap>−1,500</td><td nowrap>−87.8百万ドル</td></tr>
<tr><td nowrap>500C</td><td nowrap>+6.8%</td><td nowrap>−1,333</td><td nowrap>−66.7百万ドル</td></tr>
</tbody>
</table>

合計: プット 5,321.9百万ドル・コール 579.0百万ドル（想定元本の増減）

**全体**: IV30 45%・7日 48%・期間構造 1.05（目先の不安が強い）・プットの割高さ +4.8pt・建玉のプット/コール 1.74

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

## SOXX　145.25

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>ほぼ半々</b><br><b>（いつもとの比較はまだできない）</b><br>（プット 49%・コール 51%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>—</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>—</b><br>（前日の記録と比べられません<br>（σ を出せない日））</td></tr>
<tr><td nowrap>大きなプット</td><td nowrap>110 (−24.3%)<br>120 (−17.4%)<br>125 (−13.9%)</td></tr>
<tr><td nowrap>大きなコール☆</td><td nowrap>145 (−0.2%)<br>170 (+17.0%)<br>183.33 (+26.2%)</td></tr>
</tbody>
</table>

- σ: ①の毎日の記録が 3日分しかなく、σ を出せません（10日たまると出ます）。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>110</b> OTM</td><td nowrap>54,490 (<b>—</b>)</td><td nowrap>3.76M (<b>—</b>)</td></tr>
<tr><td nowrap><b>120</b> OTM</td><td nowrap>46,983 (<b>—</b>)</td><td nowrap>5.67M (<b>—</b>)</td></tr>
<tr><td nowrap><b>125</b> OTM</td><td nowrap>42,445 (<b>—</b>)</td><td nowrap>7.37M (<b>—</b>)</td></tr>
<tr><td nowrap><b>130</b> OTM</td><td nowrap>33,289 (<b>—</b>)</td><td nowrap>6.81M (<b>—</b>)</td></tr>
<tr><td nowrap><b>160</b> 超ITM</td><td nowrap>31,812 (<b>—</b>)</td><td nowrap>61.6M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

**コールの大きな建玉の枚数とお金**（数の多い側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>145</b> ATM</td><td nowrap>66,491 (<b>—</b>)</td><td nowrap>44.7M (<b>—</b>)</td></tr>
<tr><td nowrap><b>170</b> OTM</td><td nowrap>62,737 (<b>—</b>)</td><td nowrap>3.45M (<b>—</b>)</td></tr>
<tr><td nowrap><b>183.33</b> OTM</td><td nowrap>51,963 (<b>—</b>)</td><td nowrap>3.56M (<b>—</b>)</td></tr>
<tr><td nowrap><b>176.67</b> OTM</td><td nowrap>37,962 (<b>—</b>)</td><td nowrap>3.21M (<b>—</b>)</td></tr>
<tr><td nowrap><b>155</b> OTM</td><td nowrap>31,448 (<b>—</b>)</td><td nowrap>9.30M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>110</b> (−24.3%)</td><td nowrap>54,490 (9%)</td><td nowrap>1/15 $1.23</td></tr>
<tr><td nowrap><b>120</b> (−17.4%)</td><td nowrap>46,983 (8%)</td><td nowrap>12/18 $0.88</td></tr>
<tr><td nowrap><b>125</b> (−13.9%)</td><td nowrap>42,445 (7%)</td><td nowrap>12/18 $1.35</td></tr>
<tr><td nowrap><b>130</b> (−10.5%)</td><td nowrap>33,289 (6%)</td><td nowrap>12/4 $0.30</td></tr>
<tr><td nowrap><b>160</b> (+10.2%)</td><td nowrap>31,812 (6%)</td><td nowrap>1/15 $19.50</td></tr>
</tbody>
</table>

**コールの大きな建玉**（数の多い側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>145</b> (−0.2%)</td><td nowrap>66,491 (13%)</td><td nowrap>12/18 $6.70</td></tr>
<tr><td nowrap><b>170</b> (+17.0%)</td><td nowrap>62,737 (12%)</td><td nowrap>12/18 $0.40</td></tr>
<tr><td nowrap><b>183.33</b> (+26.2%)</td><td nowrap>51,963 (10%)</td><td nowrap>1/15 $0.73</td></tr>
<tr><td nowrap><b>176.67</b> (+21.6%)</td><td nowrap>37,962 (7%)</td><td nowrap>1/15 $1.18</td></tr>
<tr><td nowrap><b>155</b> (+6.7%)</td><td nowrap>31,448 (6%)</td><td nowrap>12/18 $2.70</td></tr>
</tbody>
</table>

### オプションの配置（図）

![SOXX のオプションの配置](SOXX_options_chart.svg)

- 今の株価でのガンマの合計は**マイナス**（−1百万ドル／1%）、ゼロガンマは **145.47**（+0.1%）。推定の幅 144.01〜146.92で、今の株価はその中（**境目**）。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/4 の満期で消える分（濃い色が残る分）。点線は 12/4 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 12/18 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 145.25 は、ゼロガンマ 145（推定の幅 144〜147）の**中（境目）**。IV の取り方で、プラスともマイナスとも言えない。12/4 の満期の後のゼロガンマは 145（−0.2%）。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>ガンマの山</td><td nowrap><b>181</b> (+24.4%)</td><td nowrap>ここまでは上げるほどディーラーのガンマ<br>（買い持ち）<br>が増え、<br>値動きが小さくなりやすい</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>176.67</b> (+21.6%)</td><td nowrap>建玉 37,962・<br>12/4 の満期には無い・<br>1/15 に 68%</td></tr>
<tr><td nowrap>平らになる</td><td nowrap><b>172</b> (+18.4%)</td><td nowrap>ここより上は、<br>上げてもディーラーのガンマがほとんど増えない。<br>壁の力が弱まり、<br>ニュートラルに近い</td></tr>
<tr><td nowrap>コールの壁（最大）</td><td nowrap><b>170</b> (+17.0%)</td><td nowrap>建玉 62,737・<br>12/4 で 1% 消える・<br>12/18 に 87%</td></tr>
<tr><td nowrap>ガンマ最大（コール）</td><td nowrap><b>155</b> (+6.7%)</td><td nowrap>—</td></tr>
<tr><td nowrap>ゼロガンマ</td><td nowrap><b>145.47</b> (+0.1%)</td><td nowrap>超えるとガンマはプラス<br>（値動きが小さくなりやすい）。<br>推定の幅 144〜147</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>145.25</b></td><td nowrap>ガンマ 境目</td></tr>
<tr><td nowrap>ガンマ最大（プット）</td><td nowrap><b>140</b> (−3.6%)</td><td nowrap>—</td></tr>
<tr><td nowrap>プットの壁</td><td nowrap><b>125</b> (−13.9%)</td><td nowrap>建玉 42,445・<br>12/4 で 5% 消える・<br>12/18 に 67%</td></tr>
<tr><td nowrap>プットの壁・ガンマの谷</td><td nowrap><b>120</b> (−17.4%)</td><td nowrap>建玉 46,983・<br>12/4 で 7% 消える・<br>12/18 に 35%。<br>マイナスが最も深い。<br>下げが加速しやすい中心</td></tr>
<tr><td nowrap>プットの壁（最大）</td><td nowrap><b>110</b> (−24.3%)</td><td nowrap>建玉 54,490・<br>12/4 で 24% 消える・<br>1/15 に 42%</td></tr>
<tr><td nowrap>次の支え</td><td nowrap><b>100</b> (−31.2%)</td><td nowrap>建玉 20,575・<br>12/4 で 4% 消える・<br>12/24 に 53%</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: ゼロガンマの境目（144〜147）を上に抜けると、ガンマはプラスの側に入り、値動きが小さくなりやすい。最大のコールの壁 **170**（+17.0%。12/4 で 1% 消える・12/18 に 87%）で止まりやすい。超えれば次の壁 **183.33**（+26.2%）。172（+18.4%）より上はガンマがほぼ平らで、壁の力が弱まる（ニュートラルに近い）。
- はね返された場合: 上の壁 170 の手前で止まり、下げて境目を割ると、ガンマはマイナスの側に入り、値動きが大きくなりやすい（ガンマの谷は 120）。下の支えは **125**→**120**→**110**。
- 次の満期（12/4）までの想定の幅は ±4.5%（139〜152）。最大のコールの壁 170 は幅の外・最大のプットの壁 110 は幅の外。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/4 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>183.33C</b> (+26.2%)</td><td nowrap>51,963</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 94%</td></tr>
<tr><td nowrap><b>176.67C</b> (+21.6%)</td><td nowrap>37,962</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 68%</td></tr>
<tr><td nowrap><b>170C</b> (+17.0%)</td><td nowrap>62,737</td><td nowrap><b>1%</b>（残る玉）<br>12/18 に 87%</td></tr>
<tr><td nowrap><b>125P</b> (−13.9%)</td><td nowrap>42,445</td><td nowrap><b>5%</b>（残る玉）<br>12/18 に 67%</td></tr>
<tr><td nowrap><b>120P</b> (−17.4%)</td><td nowrap>46,983</td><td nowrap><b>7%</b>（残る玉）<br>12/18 に 35%</td></tr>
<tr><td nowrap><b>110P</b> (−24.3%)</td><td nowrap>54,490</td><td nowrap><b>24%</b>（残る玉）<br>1/15 に 42%</td></tr>
<tr><td nowrap><b>100P</b> (−31.2%)</td><td nowrap>20,575</td><td nowrap><b>4%</b>（残る玉）<br>12/24 に 53%</td></tr>
</tbody>
</table>

- 12/4 の満期の後に残る最大の壁: プットの壁 120（今は 110）・コールの壁 170（今と同じ）。
- 主な満期（12/4 を除いて、ガンマが最大の契約 12/18 145C の満期）: 12/18。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>155C</b> (+6.7%)</td><td nowrap>建玉 −29,430（今 31,448）<br>12/18 売 12,797枚 $3.5M</td><td nowrap>上値の重し<br>（コール売り）</td></tr>
<tr><td nowrap><b>130P</b> (−10.5%)</td><td nowrap>建玉 +1,966（今 33,289）<br>1/15 売 12,718枚 $5.4M</td><td nowrap>下の防御線の建設・<br>増強<br>（プット売り）</td></tr>
<tr><td nowrap><b>150C</b> (+3.3%)</td><td nowrap>建玉 +872（今 29,442）<br>1/15 買 6,039枚 $4.7M</td><td nowrap>上げの的<br>（コール買い）</td></tr>
<tr><td nowrap><b>163.33P</b> (+12.4%)</td><td nowrap>建玉 −9（今 7,715）<br>1/15 買 1,217枚 $2.6M</td><td nowrap>下げの的・守り<br>（プット買い）</td></tr>
<tr><td nowrap><b>145C</b> (−0.2%)</td><td nowrap>建玉 +49,149（今 66,491）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>120P</b>★ (−17.4%)</td><td nowrap>建玉 +8,187（今 46,983）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**はっきりしない**（ブルとベアが拮抗（差は合計の 14%））

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **−20.5百万ドル**（ブル側 +62.6百万ドル・ベア側 −83.2百万ドル）。代金はブル側 11.3百万ドル・ベア側 21.0百万ドル。1日の売買代金 68.3億ドル（20日の平均）
- 大口が見ている価格: 下値の防御線（プット売り） **130**（−10.5%）・上値の重し（コール売り） **155**（+6.7%）・上げの的（コール買い） **150**（+3.3%）。大口は **130〜155** の幅とみている
- 深い ITM の大口（合計に入れない）: 3本・代金 27.4百万ドル（12/18 450P（向き不明）・3/19 300P（向き不明）・1/15 450P（向き不明））。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。向きは分からない

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>2/19 240P<br>+65.2%<br>建玉 0</td><td nowrap><b>買い寄り</b><br><b>（IV +46.2pt）</b><br>下げへの賭け・<br>守り（ITM）</td><td nowrap>$10M<br>1,000枚<br>Δ −$5.5M<br>IV 111%</td></tr>
<tr><td nowrap>1/15 130P<br>−10.5%<br>建玉 8,889</td><td nowrap><b>売り寄り</b><br>下値の防御線</td><td nowrap>$5.4M<br>12,718枚<br>Δ +$23M<br>IV 52%</td></tr>
<tr><td nowrap>1/15 150C<br>+3.3%<br>建玉 21,000</td><td nowrap><b>買い</b><br>上げへの賭け</td><td nowrap>$4.7M<br>6,039枚<br>Δ +$40M<br>IV 48%</td></tr>
<tr><td nowrap>12/18 155C<br>+6.7%<br>建玉 26,645</td><td nowrap><b>売り</b><br>上値の重し</td><td nowrap>$3.5M<br>12,797枚<br>Δ −$54M<br>IV 50%</td></tr>
<tr><td nowrap>1/15 163.33P<br>+12.4%<br>建玉 4,909</td><td nowrap><b>買い</b><br>下げへの賭け・<br>守り（ITM）</td><td nowrap>$2.6M<br>1,217枚<br>Δ −$13M<br>IV 43%</td></tr>
<tr><td nowrap>1/15 140C<br>−3.6%<br>建玉 8,849</td><td nowrap><b>売り寄り</b><br>上値の重し<br>（ITM）</td><td nowrap>$2.1M<br>1,671枚<br>Δ −$7.5M<br>IV 50%</td></tr>
<tr><td nowrap>3/19 168.33P<br>+15.9%<br>建玉 463</td><td nowrap><b>買い寄り</b><br><b>（IV +7.5pt）</b><br>下げへの賭け・<br>守り（ITM）</td><td nowrap>$1.3M<br>454枚<br>Δ −$2.2M<br>IV 45%</td></tr>
<tr><td nowrap>12/18 145C<br>−0.2%<br>建玉 58,999</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$1.3M<br>1,993枚<br>Δ —<br>IV 53%</td></tr>
<tr><td nowrap>1/15 370C<br>+154.7%<br>建玉 203</td><td nowrap><b>買い寄り</b><br><b>（IV +3.9pt）</b><br>上げへの賭け</td><td nowrap>$1.2M<br>85枚<br>Δ +$0.0M<br>IV 50%</td></tr>
<tr><td nowrap>1/15 305P<br>+110.0%<br>建玉 0</td><td nowrap><b>買い寄り</b><br><b>（IV +70.4pt）</b><br>下げへの賭け・<br>守り（ITM）</td><td nowrap>$1.2M<br>72枚<br>Δ −$0.4M<br>IV 185%</td></tr>
<tr><td nowrap>12/18 450P<br>+209.8%<br>建玉 8,438</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$16M<br>5,655枚<br>Δ —<br>IV —</td></tr>
<tr><td nowrap>3/19 300P<br>+106.5%<br>建玉 0</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$7.8M<br>611枚<br>Δ —<br>IV —</td></tr>
<tr><td nowrap>1/15 450P<br>+209.8%<br>建玉 3,857</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$4.0M<br>1,163枚<br>Δ —<br>IV —</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 96%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **125**（−13.9%）・120（−17.4%）・110（−24.3%）。上の重さの候補 **170**（+17.0%）・176.67（+21.6%）・183.33（+26.2%）。既に割れたプットの壁 160（+10.2%）。次の満期（12/4・3日）の想定の幅 ±4.5%（138.75〜151.75）。ガンマは境目（ゼロガンマ 145.47、推定の幅 144.01〜146.92）→ プラスともマイナスとも言えない。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>140</td><td nowrap>−3.6%</td><td nowrap>26,343</td><td nowrap>5%</td></tr>
<tr><td nowrap>130</td><td nowrap>−10.5%</td><td nowrap>33,289</td><td nowrap>6%</td></tr>
<tr><td nowrap>125</td><td nowrap>−13.9%</td><td nowrap>42,445</td><td nowrap>7%</td></tr>
<tr><td nowrap>120</td><td nowrap>−17.4%</td><td nowrap>46,983</td><td nowrap>8%</td></tr>
<tr><td nowrap>110</td><td nowrap>−24.3%</td><td nowrap>54,490</td><td nowrap>9%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>150</td><td nowrap>+3.3%</td><td nowrap>29,442</td><td nowrap>6%</td></tr>
<tr><td nowrap>155</td><td nowrap>+6.7%</td><td nowrap>31,448</td><td nowrap>6%</td></tr>
<tr><td nowrap>170</td><td nowrap>+17.0%</td><td nowrap>62,737</td><td nowrap>12%</td></tr>
<tr><td nowrap>176.67</td><td nowrap>+21.6%</td><td nowrap>37,962</td><td nowrap>7%</td></tr>
<tr><td nowrap>183.33</td><td nowrap>+26.2%</td><td nowrap>51,963</td><td nowrap>10%</td></tr>
</tbody>
</table>

**次の満期 12/4（3日）**: プットの壁 110（−24.3%）・コールの壁 160（+10.2%）・最大の痛み 140（−3.6%）・想定の幅 ±4.5%

アウト・オブ・ザ・マネーに払われた代金: プット 12.7百万ドル・コール 26.1百万ドル（プットの割合 33%）

**建玉の増減**（前回のオプション分析の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>145C</td><td nowrap>−0.2%</td><td nowrap>+49,149</td><td nowrap>712.7百万ドル</td></tr>
<tr><td nowrap>120P</td><td nowrap>−17.4%</td><td nowrap>+8,187</td><td nowrap>98.2百万ドル</td></tr>
<tr><td nowrap>134P</td><td nowrap>−7.7%</td><td nowrap>+5,063</td><td nowrap>67.8百万ドル</td></tr>
<tr><td nowrap>155C</td><td nowrap>+6.7%</td><td nowrap>−29,430</td><td nowrap>−456.2百万ドル</td></tr>
<tr><td nowrap>135C</td><td nowrap>−7.1%</td><td nowrap>−477</td><td nowrap>−6.4百万ドル</td></tr>
</tbody>
</table>

合計: プット 324.2百万ドル・コール 326.2百万ドル（想定元本の増減）

**全体**: IV30 51%・7日 58%・期間構造 1.13（目先の不安が強い）・プットの割高さ +2.8pt・建玉のプット/コール 1.09

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

## SOXL　45.98

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>ほぼ半々</b><br><b>（いつもとの比較はまだできない）</b><br>（プット 50%・コール 50%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>—</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>—</b><br>（前日の記録と比べられません<br>（σ を出せない日））</td></tr>
<tr><td nowrap>大きなプット</td><td nowrap>40 (−13.0%)<br>35 (−23.9%)<br>50 (+8.7%)</td></tr>
<tr><td nowrap>大きなコール☆</td><td nowrap>40 (−13.0%)<br>50 (+8.7%)<br>55 (+19.6%)</td></tr>
</tbody>
</table>

- σ: ①の毎日の記録が 3日分しかなく、σ を出せません（10日たまると出ます）。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>40</b> OTM</td><td nowrap>30,045 (<b>—</b>)</td><td nowrap>12.6M (<b>—</b>)</td></tr>
<tr><td nowrap><b>35</b> OTM</td><td nowrap>23,012 (<b>—</b>)</td><td nowrap>5.45M (<b>—</b>)</td></tr>
<tr><td nowrap><b>50</b> ITM</td><td nowrap>22,569 (<b>—</b>)</td><td nowrap>23.0M (<b>—</b>)</td></tr>
<tr><td nowrap><b>55</b> 超ITM</td><td nowrap>15,236 (<b>—</b>)</td><td nowrap>19.7M (<b>—</b>)</td></tr>
<tr><td nowrap><b>45</b> OTM</td><td nowrap>14,004 (<b>—</b>)</td><td nowrap>9.11M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

**コールの大きな建玉の枚数とお金**（数の多い側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>40</b> 超ITM</td><td nowrap>56,994 (<b>—</b>)</td><td nowrap>56.0M (<b>—</b>)</td></tr>
<tr><td nowrap><b>50</b> OTM</td><td nowrap>38,580 (<b>—</b>)</td><td nowrap>15.6M (<b>—</b>)</td></tr>
<tr><td nowrap><b>55</b> OTM</td><td nowrap>22,752 (<b>—</b>)</td><td nowrap>7.56M (<b>—</b>)</td></tr>
<tr><td nowrap><b>45</b> ITM</td><td nowrap>22,742 (<b>—</b>)</td><td nowrap>13.3M (<b>—</b>)</td></tr>
<tr><td nowrap><b>48</b> OTM</td><td nowrap>11,714 (<b>—</b>)</td><td nowrap>4.55M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>40</b> (−13.0%)</td><td nowrap>30,045 (14%)</td><td nowrap>1/15 $6.17</td></tr>
<tr><td nowrap><b>35</b> (−23.9%)</td><td nowrap>23,012 (11%)</td><td nowrap>12/18 $2.09</td></tr>
<tr><td nowrap><b>50</b> (+8.7%)</td><td nowrap>22,569 (11%)</td><td nowrap>1/15 $11.53</td></tr>
<tr><td nowrap><b>55</b> (+19.6%)</td><td nowrap>15,236 (7%)</td><td nowrap>12/18 $12.00</td></tr>
<tr><td nowrap><b>45</b> (−2.1%)</td><td nowrap>14,004 (7%)</td><td nowrap>1/15 $8.57</td></tr>
</tbody>
</table>

**コールの大きな建玉**（数の多い側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>40</b> (−13.0%)</td><td nowrap>56,994 (20%)</td><td nowrap>12/31 $10.60</td></tr>
<tr><td nowrap><b>50</b> (+8.7%)</td><td nowrap>38,580 (14%)</td><td nowrap>12/4 $1.44</td></tr>
<tr><td nowrap><b>55</b> (+19.6%)</td><td nowrap>22,752 (8%)</td><td nowrap>1/15 $5.55</td></tr>
<tr><td nowrap><b>45</b> (−2.1%)</td><td nowrap>22,742 (8%)</td><td nowrap>12/4 $3.55</td></tr>
<tr><td nowrap><b>48</b> (+4.4%)</td><td nowrap>11,714 (4%)</td><td nowrap>12/4 $2.09</td></tr>
</tbody>
</table>

### オプションの配置（図）

![SOXL のオプションの配置](SOXL_options_chart.svg)

- 今の株価でのガンマの合計は**プラス**（+9百万ドル／1%）、ゼロガンマは **37.19**（−19.1%）。推定の幅 36.82〜37.74。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/4 の満期で消える分（濃い色が残る分）。点線は 12/4 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 12/31 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 45.98 は、ゼロガンマ 37.2（推定の幅 36.8〜37.7）の**上（プラス）**。値動きが小さくなりやすい。12/4 の満期の後のゼロガンマは 38.3（−16.6%）。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>次の壁</td><td nowrap><b>60</b> (+30.5%)</td><td nowrap>建玉 37,443・<br>12/4 で 21% 消える・<br>12/18 に 34%</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>55</b> (+19.6%)</td><td nowrap>建玉 22,752・<br>12/4 で 30% 消える・<br>1/15 に 43%</td></tr>
<tr><td nowrap>コールの壁（最大）・ガンマ最大（コール）</td><td nowrap><b>50</b> (+8.7%)</td><td nowrap>建玉 38,580・<br>12/4 で 37% 消える・<br>1/15 に 25%</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>48</b> (+4.4%)</td><td nowrap>建玉 11,714・<br>12/4 で 42% 消える・<br>12/18 に 31%</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>45.98</b></td><td nowrap>ガンマ プラス</td></tr>
<tr><td nowrap>プットの壁</td><td nowrap><b>45</b> (−2.1%)</td><td nowrap>建玉 14,004・<br>12/4 で 14% 消える・<br>1/15 に 42%</td></tr>
<tr><td nowrap>プットの壁（最大）・ガンマ最大（プット）</td><td nowrap><b>40</b> (−13.0%)</td><td nowrap>建玉 30,045・<br>12/4 で 16% 消える・<br>1/15 に 38%</td></tr>
<tr><td nowrap>ゼロガンマ</td><td nowrap><b>37.19</b> (−19.1%)</td><td nowrap>割るとガンマはマイナス<br>（値動きが大きくなりやすい）。<br>推定の幅 36.8〜37.7</td></tr>
<tr><td nowrap>プットの壁</td><td nowrap><b>35</b> (−23.9%)</td><td nowrap>建玉 23,012・<br>12/4 で 18% 消える・<br>12/18 に 41%</td></tr>
<tr><td nowrap>ガンマの谷</td><td nowrap><b>25.3</b> (−45.0%)</td><td nowrap>マイナスが最も深い。<br>下げが加速しやすい中心</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: 今はプラスのガンマの中で、上の壁までは値動きが小さくなりやすい。最大のコールの壁 **50**（+8.7%。12/4 で 37% 消える・1/15 に 25%）で止まりやすい。超えれば次の壁 **60**（+30.5%）。
- はね返された場合: 上の壁 48 の手前で止まり、ゼロガンマ 37.2（−19.1%）を割ると、ガンマはマイナスになり、値動きが大きくなりやすい（ガンマの谷は 25.3）。下の支えは **45**→**40**→**35**。
- 次の満期（12/4）までの想定の幅は ±13.3%（39.9〜52.1）。最大のコールの壁 50 は幅の中・最大のプットの壁 40 は幅の中。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/4 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>60C</b> (+30.5%)</td><td nowrap>37,443</td><td nowrap><b>21%</b>（残る玉）<br>12/18 に 34%</td></tr>
<tr><td nowrap><b>55C</b> (+19.6%)</td><td nowrap>22,752</td><td nowrap><b>30%</b>（残る玉）<br>1/15 に 43%</td></tr>
<tr><td nowrap><b>50C</b> (+8.7%)</td><td nowrap>38,580</td><td nowrap><b>37%</b><br>（半分ほど消える）<br>1/15 に 25%</td></tr>
<tr><td nowrap><b>48C</b> (+4.4%)</td><td nowrap>11,714</td><td nowrap><b>42%</b><br>（半分ほど消える）<br>12/18 に 31%</td></tr>
<tr><td nowrap><b>45P</b> (−2.1%)</td><td nowrap>14,004</td><td nowrap><b>14%</b>（残る玉）<br>1/15 に 42%</td></tr>
<tr><td nowrap><b>40P</b> (−13.0%)</td><td nowrap>30,045</td><td nowrap><b>16%</b>（残る玉）<br>1/15 に 38%</td></tr>
<tr><td nowrap><b>35P</b> (−23.9%)</td><td nowrap>23,012</td><td nowrap><b>18%</b>（残る玉）<br>12/18 に 41%</td></tr>
<tr><td nowrap><b>25P</b> (−45.6%)</td><td nowrap>99,870</td><td nowrap><b>38%</b><br>（半分ほど消える）<br>1/15 に 29%</td></tr>
</tbody>
</table>

- 12/4 の満期の後に残る最大の壁: プットの壁 40（今と同じ）・コールの壁 50（今と同じ）。
- 主な満期（12/4 を除いて、ガンマが最大の契約 12/31 40C の満期）: 12/31。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>45C</b> (−2.1%)</td><td nowrap>建玉 +5,819（今 22,742）<br>12/4 買 13,508枚 $4.8M<br>12/18 売 3,125枚 $2.1M</td><td nowrap>上げの的<br>（コール買い）</td></tr>
<tr><td nowrap><b>48C</b>★ (+4.4%)</td><td nowrap>建玉 +3,556（今 11,714）<br>12/11 買 5,167枚 $2.1M</td><td nowrap>上げの的<br>（コール買い）</td></tr>
<tr><td nowrap><b>43C</b> (−6.5%)</td><td nowrap>建玉 +1,163（今 6,306）<br>12/4 売 4,364枚 $2.1M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>44C</b> (−4.3%)</td><td nowrap>建玉 +891（今 7,887）<br>12/4 売 5,639枚 $2.3M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>50C</b>★ (+8.7%)</td><td nowrap>建玉 +6,650（今 38,580）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>40C</b> (−13.0%)</td><td nowrap>建玉 −6,116（今 56,994）</td><td nowrap>コールの建玉の減少</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**はっきりしない**（ブルとベアが拮抗（差は合計の 9%）） — SOXL はレバ3倍。半導体に直すと **はっきりしない**

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **−9.2百万ドル**（ブル側 +45.6百万ドル・ベア側 −54.8百万ドル）。代金はブル側 11.4百万ドル・ベア側 9.8百万ドル。1日の売買代金 137.0億ドル（20日の平均）
- 大口が見ている価格: 下値の防御線（プット売り） **45**（−2.1%）・上値の重し（コール売り） **50**（+8.7%）・上げの的（コール買い） **48**（+4.4%）。大口は **45〜50** の幅とみている
- 深い ITM の大口（合計に入れない）: 3本・代金 20.2百万ドル（12/18 140P（向き不明）・12/18 165P買・1/15 250P売）。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。そのまま賭けとみると −0.2百万ドル 分

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>12/4 45C<br>−2.1%<br>建玉 9,864</td><td nowrap><b>買い寄り</b><br><b>（IV +4.4pt）</b><br>上げへの賭け<br>組の片側かも</td><td nowrap>$4.8M<br>13,508枚<br>Δ +$18M<br>IV 185%</td></tr>
<tr><td nowrap>12/4 44C<br>−4.3%<br>建玉 3,355</td><td nowrap><b>売り寄り</b><br>上値の重し<br>組の片側かも</td><td nowrap>$2.3M<br>5,639枚<br>Δ −$8.2M<br>IV 188%</td></tr>
<tr><td nowrap>12/18 45C<br>−2.1%<br>建玉 5,243</td><td nowrap><b>売り</b><br>上値の重し<br>（ITM）</td><td nowrap>$2.1M<br>3,125枚<br>Δ −$8.5M<br>IV 161%</td></tr>
<tr><td nowrap>12/4 43C<br>−6.5%<br>建玉 2,274</td><td nowrap><b>売り</b><br>上値の重し<br>組の片側かも</td><td nowrap>$2.1M<br>4,364枚<br>Δ −$14M<br>IV 192%</td></tr>
<tr><td nowrap>12/11 48C<br>+4.4%<br>建玉 2,279</td><td nowrap><b>買い寄り</b><br><b>（IV +1.9pt）</b><br>上げへの賭け</td><td nowrap>$2.1M<br>5,167枚<br>Δ +$5.8M<br>IV 161%</td></tr>
<tr><td nowrap>12/4 50C<br>+8.7%<br>建玉 14,243</td><td nowrap><b>売り</b><br>上値の重し<br>組の片側かも</td><td nowrap>$2.0M<br>13,590枚<br>Δ −$20M<br>IV 175%</td></tr>
<tr><td nowrap>12/4 42C<br>−8.7%<br>建玉 3,123</td><td nowrap><b>買い寄り</b><br><b>（IV +8.1pt）</b><br>上げへの賭け<br>組の片側かも</td><td nowrap>$1.9M<br>3,483枚<br>Δ +$5.8M<br>IV 196%</td></tr>
<tr><td nowrap>1/15 45C<br>−2.1%<br>建玉 4,182</td><td nowrap><b>売り</b><br>上値の重し<br>（ITM）</td><td nowrap>$1.3M<br>1,396枚<br>Δ −$4.0M<br>IV 143%</td></tr>
<tr><td nowrap>12/11 45P<br>−2.1%<br>建玉 1,361</td><td nowrap><b>売り</b><br>下値の防御線</td><td nowrap>$1.3M<br>2,841枚<br>Δ +$5.4M<br>IV 170%</td></tr>
<tr><td nowrap>12/4 46C<br>+0.0%<br>建玉 1,807</td><td nowrap><b>買い</b><br>上げへの賭け<br>組の片側かも</td><td nowrap>$1.3M<br>4,261枚<br>Δ +$10M<br>IV 183%</td></tr>
<tr><td nowrap>12/18 140P<br>+204.5%<br>建玉 3</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$15M<br>1,552枚<br>Δ —<br>IV 232%</td></tr>
<tr><td nowrap>12/18 165P<br>+258.8%<br>建玉 0</td><td nowrap><b>買い寄り</b><br><b>（IV +92.3pt）</b><br>深い ITM の買い</td><td nowrap>$2.8M<br>236枚<br>Δ −$0.5M<br>IV 350%</td></tr>
<tr><td nowrap>1/15 250P<br>+443.7%<br>建玉 0</td><td nowrap><b>売り寄り</b><br><b>（IV −3.8pt）</b><br>深い ITM の売り</td><td nowrap>$2.8M<br>135枚<br>Δ +$0.3M<br>IV 192%</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 100%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **45**（−2.1%）・40（−13.0%）・35（−23.9%）。上の重さの候補 **48**（+4.4%）・50（+8.7%）・55（+19.6%）。既に割れたプットの壁 50（+8.7%）。次の満期（12/4・3日）の想定の幅 ±13.3%（39.88〜52.08）。ガンマはプラス側（ゼロガンマ 37.19）→ 値動きが小さくなりやすい。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>45</td><td nowrap>−2.1%</td><td nowrap>14,004</td><td nowrap>7%</td></tr>
<tr><td nowrap>41</td><td nowrap>−10.8%</td><td nowrap>7,772</td><td nowrap>4%</td></tr>
<tr><td nowrap>40</td><td nowrap>−13.0%</td><td nowrap>30,045</td><td nowrap>14%</td></tr>
<tr><td nowrap>39</td><td nowrap>−15.2%</td><td nowrap>7,609</td><td nowrap>4%</td></tr>
<tr><td nowrap>35</td><td nowrap>−23.9%</td><td nowrap>23,012</td><td nowrap>11%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>47</td><td nowrap>+2.2%</td><td nowrap>8,954</td><td nowrap>3%</td></tr>
<tr><td nowrap>48</td><td nowrap>+4.4%</td><td nowrap>11,714</td><td nowrap>4%</td></tr>
<tr><td nowrap>49</td><td nowrap>+6.6%</td><td nowrap>9,089</td><td nowrap>3%</td></tr>
<tr><td nowrap>50</td><td nowrap>+8.7%</td><td nowrap>38,580</td><td nowrap>14%</td></tr>
<tr><td nowrap>55</td><td nowrap>+19.6%</td><td nowrap>22,752</td><td nowrap>8%</td></tr>
</tbody>
</table>

**次の満期 12/4（3日）**: プットの壁 40（−13.0%）・コールの壁 50（+8.7%）・最大の痛み 39（−15.2%）・想定の幅 ±13.3%

アウト・オブ・ザ・マネーに払われた代金: プット 12.0百万ドル・コール 20.5百万ドル（プットの割合 37%）

**建玉の増減**（前回のオプション分析の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>50C</td><td nowrap>+8.7%</td><td nowrap>+6,650</td><td nowrap>33.2百万ドル</td></tr>
<tr><td nowrap>45C</td><td nowrap>−2.1%</td><td nowrap>+5,819</td><td nowrap>26.2百万ドル</td></tr>
<tr><td nowrap>55C</td><td nowrap>+19.6%</td><td nowrap>+5,546</td><td nowrap>30.5百万ドル</td></tr>
<tr><td nowrap>40C</td><td nowrap>−13.0%</td><td nowrap>−6,116</td><td nowrap>−24.5百万ドル</td></tr>
<tr><td nowrap>35C</td><td nowrap>−23.9%</td><td nowrap>−4,615</td><td nowrap>−16.2百万ドル</td></tr>
</tbody>
</table>

合計: プット 34.3百万ドル・コール 114.7百万ドル（想定元本の増減）

**全体**: IV30 146%・7日 169%・期間構造 1.15（目先の不安が強い）・プットの割高さ +6.1pt・建玉のプット/コール 0.89

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

## SOXS　41.06

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>コール（買う権利）</b><br><b>のほうが多い</b><br><b>（いつもとの比較はまだできない）</b><br>（プット 31%・コール 69%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>—</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>—</b><br>（前日の記録と比べられません<br>（σ を出せない日））</td></tr>
<tr><td nowrap>大きなプット</td><td nowrap>30 (−26.9%)<br>40 (−2.6%)<br>50 (+21.8%)</td></tr>
<tr><td nowrap>大きなコール☆</td><td nowrap>50 (+21.8%)<br>40 (−2.6%)<br>48 (+16.9%)</td></tr>
</tbody>
</table>

- σ: ①の毎日の記録が 3日分しかなく、σ を出せません（10日たまると出ます）。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>30</b> OTM</td><td nowrap>7,021 (<b>—</b>)</td><td nowrap>1.36M (<b>—</b>)</td></tr>
<tr><td nowrap><b>40</b> OTM</td><td nowrap>5,006 (<b>—</b>)</td><td nowrap>2.58M (<b>—</b>)</td></tr>
<tr><td nowrap><b>50</b> 超ITM</td><td nowrap>3,992 (<b>—</b>)</td><td nowrap>4.85M (<b>—</b>)</td></tr>
<tr><td nowrap><b>35</b> OTM</td><td nowrap>3,576 (<b>—</b>)</td><td nowrap>0.65M (<b>—</b>)</td></tr>
<tr><td nowrap><b>45</b> ITM</td><td nowrap>2,756 (<b>—</b>)</td><td nowrap>2.24M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

**コールの大きな建玉の枚数とお金**（数の多い側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>50</b> OTM</td><td nowrap>5,829 (<b>—</b>)</td><td nowrap>1.83M (<b>—</b>)</td></tr>
<tr><td nowrap><b>40</b> ITM</td><td nowrap>4,981 (<b>—</b>)</td><td nowrap>4.19M (<b>—</b>)</td></tr>
<tr><td nowrap><b>48</b> OTM</td><td nowrap>1,952 (<b>—</b>)</td><td nowrap>0.35M (<b>—</b>)</td></tr>
<tr><td nowrap><b>34</b> 超ITM</td><td nowrap>1,944 (<b>—</b>)</td><td nowrap>2.01M (<b>—</b>)</td></tr>
<tr><td nowrap><b>45</b> OTM</td><td nowrap>1,358 (<b>—</b>)</td><td nowrap>0.91M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>30</b> (−26.9%)</td><td nowrap>7,021 (16%)</td><td nowrap>1/15 $2.75</td></tr>
<tr><td nowrap><b>40</b> (−2.6%)</td><td nowrap>5,006 (11%)</td><td nowrap>12/18 $5.00</td></tr>
<tr><td nowrap><b>50</b> (+21.8%)</td><td nowrap>3,992 (9%)</td><td nowrap>12/31 $13.22</td></tr>
<tr><td nowrap><b>35</b> (−14.8%)</td><td nowrap>3,576 (8%)</td><td nowrap>12/4 $0.46</td></tr>
<tr><td nowrap><b>45</b> (+9.6%)</td><td nowrap>2,756 (6%)</td><td nowrap>1/8 $9.73</td></tr>
</tbody>
</table>

**コールの大きな建玉**（数の多い側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>50</b> (+21.8%)</td><td nowrap>5,829 (22%)</td><td nowrap>12/4 $0.68</td></tr>
<tr><td nowrap><b>40</b> (−2.6%)</td><td nowrap>4,981 (19%)</td><td nowrap>1/15 $8.95</td></tr>
<tr><td nowrap><b>48</b> (+16.9%)</td><td nowrap>1,952 (7%)</td><td nowrap>12/4 $0.92</td></tr>
<tr><td nowrap><b>34</b> (−17.2%)</td><td nowrap>1,944 (7%)</td><td nowrap>12/18 $10.20</td></tr>
<tr><td nowrap><b>45</b> (+9.6%)</td><td nowrap>1,358 (5%)</td><td nowrap>1/15 $7.53</td></tr>
</tbody>
</table>

### オプションの配置（図）

![SOXS のオプションの配置](SOXS_options_chart.svg)

- 今の株価でのガンマの合計は**プラス**（+0百万ドル／1%）、ゼロガンマは **39.27**（−4.4%）。推定の幅 37.14〜41.03。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/4 の満期で消える分（濃い色が残る分）。点線は 12/4 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 1/15 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 41.06 は、ゼロガンマ 39.3（推定の幅 37.1〜41.0）の**上（プラス）**。値動きが小さくなりやすい。12/4 の満期の後のゼロガンマは 35.5（−13.6%）。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>次の壁</td><td nowrap><b>60</b> (+46.1%)</td><td nowrap>建玉 5,230・<br>12/4 で 36% 消える・<br>12/18 に 22%</td></tr>
<tr><td nowrap>コールの壁（最大）・ガンマ最大（コール）</td><td nowrap><b>50</b> (+21.8%)</td><td nowrap>建玉 5,829・<br>12/4 で 35% 消える・<br>1/15 に 34%</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>48</b> (+16.9%)</td><td nowrap>建玉 1,952・<br>12/4 で 80% 消える</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>45</b> (+9.6%)</td><td nowrap>建玉 1,358・<br>12/4 で 6% 消える・<br>1/15 に 75%</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>41.06</b></td><td nowrap>ガンマ プラス</td></tr>
<tr><td nowrap>プットの壁・ガンマ最大（プット）</td><td nowrap><b>40</b> (−2.6%)</td><td nowrap>建玉 5,006・<br>12/4 で 19% 消える・<br>12/18 に 33%</td></tr>
<tr><td nowrap>ゼロガンマ</td><td nowrap><b>39.27</b> (−4.4%)</td><td nowrap>割るとガンマはマイナス<br>（値動きが大きくなりやすい）。<br>推定の幅 37.1〜41.0</td></tr>
<tr><td nowrap>プットの壁</td><td nowrap><b>35</b> (−14.8%)</td><td nowrap>建玉 3,576・<br>12/4 で 43% 消える・<br>12/18 に 31%</td></tr>
<tr><td nowrap>ガンマの谷</td><td nowrap><b>31.6</b> (−23.0%)</td><td nowrap>マイナスが最も深い。<br>下げが加速しやすい中心</td></tr>
<tr><td nowrap>プットの壁（最大）</td><td nowrap><b>30</b> (−26.9%)</td><td nowrap>建玉 7,021・<br>12/4 で 14% 消える・<br>1/15 に 61%</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: 今はプラスのガンマの中で、上の壁までは値動きが小さくなりやすい。最大のコールの壁 **50**（+21.8%。12/4 で 35% 消える・1/15 に 34%）で止まりやすい。超えれば次の壁 **60**（+46.1%）。
- はね返された場合: 上の壁 45 の手前で止まり、ゼロガンマ 39.3（−4.4%）を割ると、ガンマはマイナスになり、値動きが大きくなりやすい（ガンマの谷は 31.6）。下の支えは **40**→**35**（12/4 で 43% 消える）→**30**。
- 次の満期（12/4）までの想定の幅は ±13.5%（35.5〜46.6）。最大のコールの壁 50 は幅の外・最大のプットの壁 30 は幅の外。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/4 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>60C</b> (+46.1%)</td><td nowrap>5,230</td><td nowrap><b>36%</b><br>（半分ほど消える）<br>12/18 に 22%</td></tr>
<tr><td nowrap><b>50C</b> (+21.8%)</td><td nowrap>5,829</td><td nowrap><b>35%</b><br>（半分ほど消える）<br>1/15 に 34%</td></tr>
<tr><td nowrap><b>48C</b> (+16.9%)</td><td nowrap>1,952</td><td nowrap><b>80%</b>（消える玉）<br>1/15 に 7%</td></tr>
<tr><td nowrap><b>45C</b> (+9.6%)</td><td nowrap>1,358</td><td nowrap><b>6%</b>（残る玉）<br>1/15 に 75%</td></tr>
<tr><td nowrap><b>40P</b> (−2.6%)</td><td nowrap>5,006</td><td nowrap><b>19%</b>（残る玉）<br>12/18 に 33%</td></tr>
<tr><td nowrap><b>35P</b> (−14.8%)</td><td nowrap>3,576</td><td nowrap><b>43%</b><br>（半分ほど消える）<br>12/18 に 31%</td></tr>
<tr><td nowrap><b>30P</b> (−26.9%)</td><td nowrap>7,021</td><td nowrap><b>14%</b>（残る玉）<br>1/15 に 61%</td></tr>
<tr><td nowrap><b>20P</b> (−51.3%)</td><td nowrap>2,129</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 100%</td></tr>
</tbody>
</table>

- 12/4 の満期の後に残る最大の壁: プットの壁 30（今と同じ）・コールの壁 50（今と同じ）。
- 主な満期（12/4 を除いて、ガンマが最大の契約 1/15 40C の満期）: 1/15。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>45C</b>★ (+9.6%)</td><td nowrap>建玉 +166（今 1,358）<br>12/4 買 3,511枚 $0.5M</td><td nowrap>上げの的<br>（コール買い）</td></tr>
<tr><td nowrap><b>50C</b>★ (+21.8%)</td><td nowrap>建玉 +2,577（今 5,829）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>48C</b>★ (+16.9%)</td><td nowrap>建玉 +1,559（今 1,952）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>52P</b> (+26.6%)</td><td nowrap>建玉 +943（今 1,524）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>49C</b> (+19.3%)</td><td nowrap>建玉 +653（今 1,048）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>40P</b>★ (−2.6%)</td><td nowrap>建玉 +545（今 5,006）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**ブル 🐂・強さ 小**（売買代金の 0.2%） — SOXS は逆レバ3倍。半導体に直すと **ベア 🐻**

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **+11.8百万ドル**（ブル側 +11.8百万ドル・ベア側 0）。代金はブル側 7.8百万ドル・ベア側 0。1日の売買代金 64.3億ドル（20日の平均）
- 大口が見ている価格: 下値の防御線（プット売り） **30**（−26.9%）・上げの的（コール買い） **45**（+9.6%）
- 深い ITM の大口（合計に入れない）: 3本・代金 1.3百万ドル（12/11 75P買・12/11 65P売・12/4 50P売）。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。そのまま賭けとみると +1.1百万ドル 分

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>1/8 56.5P<br>+37.6%<br>建玉 757</td><td nowrap><b>売り寄り</b><br><b>（IV −23.7pt）</b><br>下値の防御線<br>（ITM）<br>（原指数には逆）</td><td nowrap>$2.9M<br>1,514枚<br>Δ +$2.1M<br>IV 150%</td></tr>
<tr><td nowrap>1/8 54P<br>+31.5%<br>建玉 2</td><td nowrap><b>売り</b><br>下値の防御線<br>（ITM）<br>（原指数には逆）</td><td nowrap>$2.1M<br>1,204枚<br>Δ +$3.0M<br>IV 158%</td></tr>
<tr><td nowrap>12/18 54P<br>+31.5%<br>建玉 8</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$1.8M<br>1,204枚<br>Δ —<br>IV 158%</td></tr>
<tr><td nowrap>12/4 45C<br>+9.6%<br>建玉 88</td><td nowrap><b>買い寄り</b><br><b>（IV +43.0pt）</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.5M<br>3,511枚<br>Δ +$2.4M<br>IV 197%</td></tr>
<tr><td nowrap>2/19 61P<br>+48.5%<br>建玉 204</td><td nowrap><b>売り寄り</b><br><b>（IV −14.3pt）</b><br>下値の防御線<br>（ITM）<br>（原指数には逆）</td><td nowrap>$0.5M<br>195枚<br>Δ +$0.2M<br>IV 147%</td></tr>
<tr><td nowrap>1/15 64P<br>+55.9%<br>建玉 112</td><td nowrap><b>売り寄り</b><br><b>（IV −32.0pt）</b><br>下値の防御線<br>（ITM）<br>（原指数には逆）</td><td nowrap>$0.4M<br>173枚<br>Δ +$0.3M<br>IV 145%</td></tr>
<tr><td nowrap>1/15 30P<br>−26.9%<br>建玉 4,310</td><td nowrap><b>売り</b><br>下値の防御線<br>（原指数には逆）</td><td nowrap>$0.4M<br>1,459枚<br>Δ +$1.1M<br>IV 142%</td></tr>
<tr><td nowrap>1/8 83C<br>+102.1%<br>建玉 627</td><td nowrap><b>買い寄り</b><br><b>（IV +24.8pt）</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.3M<br>1,254枚<br>Δ +$0.6M<br>IV 202%</td></tr>
<tr><td nowrap>12/31 50P<br>+21.8%<br>建玉 1,111</td><td nowrap><b>売り</b><br>下値の防御線<br>（ITM）<br>（原指数には逆）</td><td nowrap>$0.3M<br>238枚<br>Δ +$0.6M<br>IV 155%</td></tr>
<tr><td nowrap>12/4 46C<br>+12.0%<br>建玉 35</td><td nowrap><b>買い寄り</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.3M<br>2,477枚<br>Δ +$1.5M<br>IV 200%</td></tr>
<tr><td nowrap>12/11 75P<br>+82.6%<br>建玉 103</td><td nowrap><b>買い寄り</b><br><b>（IV +4.0pt）</b><br>深い ITM の買い</td><td nowrap>$0.7M<br>204枚<br>Δ −$0.4M<br>IV 237%</td></tr>
<tr><td nowrap>12/11 65P<br>+58.3%<br>建玉 52</td><td nowrap><b>売り寄り</b><br><b>（IV −5.3pt）</b><br>深い ITM の売り</td><td nowrap>$0.3M<br>145枚<br>Δ +$0.3M<br>IV 219%</td></tr>
<tr><td nowrap>12/4 50P<br>+21.8%<br>建玉 952</td><td nowrap><b>売り</b><br>深い ITM の売り</td><td nowrap>$0.3M<br>343枚<br>Δ +$1.2M<br>IV 174%</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 81%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **40**（−2.6%）・35（−14.8%）・30（−26.9%）。上の重さの候補 **45**（+9.6%）・48（+16.9%）・50（+21.8%）。既に割れたプットの壁 50（+21.8%）。次の満期（12/4・3日）の想定の幅 ±13.5%（35.50〜46.62）。ガンマはプラス側（ゼロガンマ 39.27）→ 値動きが小さくなりやすい。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>40</td><td nowrap>−2.6%</td><td nowrap>5,006</td><td nowrap>11%</td></tr>
<tr><td nowrap>38</td><td nowrap>−7.5%</td><td nowrap>1,372</td><td nowrap>3%</td></tr>
<tr><td nowrap>35</td><td nowrap>−14.8%</td><td nowrap>3,576</td><td nowrap>8%</td></tr>
<tr><td nowrap>34</td><td nowrap>−17.2%</td><td nowrap>1,388</td><td nowrap>3%</td></tr>
<tr><td nowrap>30</td><td nowrap>−26.9%</td><td nowrap>7,021</td><td nowrap>16%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>45</td><td nowrap>+9.6%</td><td nowrap>1,358</td><td nowrap>5%</td></tr>
<tr><td nowrap>48</td><td nowrap>+16.9%</td><td nowrap>1,952</td><td nowrap>7%</td></tr>
<tr><td nowrap>49</td><td nowrap>+19.3%</td><td nowrap>1,048</td><td nowrap>4%</td></tr>
<tr><td nowrap>50</td><td nowrap>+21.8%</td><td nowrap>5,829</td><td nowrap>22%</td></tr>
<tr><td nowrap>52</td><td nowrap>+26.6%</td><td nowrap>1,039</td><td nowrap>4%</td></tr>
</tbody>
</table>

**次の満期 12/4（3日）**: プットの壁 35（−14.8%）・コールの壁 50（+21.8%）・最大の痛み 49（+19.3%）・想定の幅 ±13.5%

アウト・オブ・ザ・マネーに払われた代金: プット 1.6百万ドル・コール 5.8百万ドル（プットの割合 22%）

**建玉の増減**（前回のオプション分析の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>50C</td><td nowrap>+21.8%</td><td nowrap>+2,577</td><td nowrap>12.9百万ドル</td></tr>
<tr><td nowrap>48C</td><td nowrap>+16.9%</td><td nowrap>+1,559</td><td nowrap>7.5百万ドル</td></tr>
<tr><td nowrap>52P</td><td nowrap>+26.6%</td><td nowrap>+943</td><td nowrap>4.9百万ドル</td></tr>
<tr><td nowrap>30P</td><td nowrap>−26.9%</td><td nowrap>−351</td><td nowrap>−1.1百万ドル</td></tr>
<tr><td nowrap>41.5P</td><td nowrap>+1.1%</td><td nowrap>−121</td><td nowrap>−0.5百万ドル</td></tr>
</tbody>
</table>

合計: プット 18.2百万ドル・コール 33.3百万ドル（想定元本の増減）

**全体**: IV30 157%・7日 167%・期間構造 1.06（目先の不安が強い）・プットの割高さ −9.8pt・建玉のプット/コール 0.51

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

## QQQ　669.77

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>いつも並み（偏りは小さい）</b><br>（プット 51%・コール 49%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>コール側に 0.5σ</b><br><b>（1σ 未満で、偏りは小さい）</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>コール側へ 0.1σ</b><br>（11/30 コール側に 0.4σ<br>（プット÷コール 1.07）<br>→ 今 コール側に 0.5σ<br>（1.05））</td></tr>
<tr><td nowrap>大きなプット☆</td><td nowrap>600 (−10.4%) 0.99/0.31▼<br>550 (−17.9%) 1.2▲/0.15▼<br>650 (−3.0%) 1.1▲/1.0</td></tr>
<tr><td nowrap>大きなコール</td><td nowrap>700 (+4.5%) 1.1▲/6.0▲<br>680 (+1.5%)<br>1.2▲▲/11.9▲▲<br>720 (+7.5%) 1.1▲▲/1.3</td></tr>
</tbody>
</table>

- σ: いつも（10/9〜11/30 の 28日）のプット÷コールは平均 1.18、今は 1.05。記録が60日たまるまでは目安。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（数の多い側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>600</b> OTM</td><td nowrap>179,655 (<b>0.99</b>)</td><td nowrap>45.6M (<b>0.31▼</b>)</td></tr>
<tr><td nowrap><b>550</b> OTM</td><td nowrap>175,291 (<b>1.2▲</b>)</td><td nowrap>21.6M (<b>0.15▼</b>)</td></tr>
<tr><td nowrap><b>650</b> OTM</td><td nowrap>153,958 (<b>1.1▲</b>)</td><td nowrap>148M (<b>1.0</b>)</td></tr>
<tr><td nowrap><b>590</b> OTM</td><td nowrap>148,376<br>(<b>1.2▲▲</b>)</td><td nowrap>24.4M (<b>0.17▼</b>)</td></tr>
<tr><td nowrap><b>620</b> OTM</td><td nowrap>148,227<br>(<b>1.3▲▲</b>)</td><td nowrap>54.8M (<b>0.38▼</b>)</td></tr>
</tbody>
</table>

- 平常（11/6〜11/30 の 16日、うち 10日は値段を推定）の中央値: 枚数 1番目 181,736枚・2番目 152,208枚・3番目 146,198枚・4番目 123,308枚・5番目 111,534枚。金額 146Mドル（大きなプット 80本）。30日分の記録がたまるまでは目安。
- プットの建玉の合計（45日以内・株価の ±30%）: 3,788,513枚＝平常の1.2倍 ▲▲。

**コールの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>700</b> OTM</td><td nowrap>196,527 (<b>1.1▲</b>)</td><td nowrap>94.1M (<b>6.0▲</b>)</td></tr>
<tr><td nowrap><b>680</b> OTM</td><td nowrap>168,744<br>(<b>1.2▲▲</b>)</td><td nowrap>188M (<b>11.9▲▲</b>)</td></tr>
<tr><td nowrap><b>720</b> OTM</td><td nowrap>139,226<br>(<b>1.1▲▲</b>)</td><td nowrap>20.4M (<b>1.3</b>)</td></tr>
<tr><td nowrap><b>800</b> OTM</td><td nowrap>136,210<br>(<b>1.3▲▲</b>)</td><td nowrap>1.39M (<b>0.09▼</b>)</td></tr>
<tr><td nowrap><b>715</b> OTM</td><td nowrap>114,831 (<b>1.1▲</b>)</td><td nowrap>23.9M (<b>1.5</b>)</td></tr>
</tbody>
</table>

- 平常（11/6〜11/30 の 16日、うち 10日は値段を推定）の中央値: 枚数 1番目 180,942枚・2番目 143,886枚・3番目 123,251枚・4番目 105,159枚・5番目 101,428枚。金額 15.8Mドル（大きなコール 80本）。30日分の記録がたまるまでは目安。
- コールの建玉の合計（45日以内・株価の ±30%）: 3,388,703枚＝平常の1.2倍 ▲。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（数の多い側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>600</b> (−10.4%)</td><td nowrap>179,655 (5%)</td><td nowrap>12/18 $1.75</td></tr>
<tr><td nowrap><b>550</b> (−17.9%)</td><td nowrap>175,291 (5%)</td><td nowrap>1/15 $2.09</td></tr>
<tr><td nowrap><b>650</b> (−3.0%)</td><td nowrap>153,958 (4%)</td><td nowrap>1/15 $14.20</td></tr>
<tr><td nowrap><b>590</b> (−11.9%)</td><td nowrap>148,376 (4%)</td><td nowrap>12/18 $1.35</td></tr>
<tr><td nowrap><b>620</b> (−7.4%)</td><td nowrap>148,227 (4%)</td><td nowrap>12/18 $3.06</td></tr>
</tbody>
</table>

**コールの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>700</b> (+4.5%)</td><td nowrap>196,527 (6%)</td><td nowrap>12/18 $3.21</td></tr>
<tr><td nowrap><b>680</b> (+1.5%)</td><td nowrap>168,744 (5%)</td><td nowrap>12/18 $9.58</td></tr>
<tr><td nowrap><b>720</b> (+7.5%)</td><td nowrap>139,226 (4%)</td><td nowrap>12/18 $0.82</td></tr>
<tr><td nowrap><b>800</b> (+19.4%)</td><td nowrap>136,210 (4%)</td><td nowrap>12/18 $0.04</td></tr>
<tr><td nowrap><b>715</b> (+6.8%)</td><td nowrap>114,831 (3%)</td><td nowrap>12/18 $1.17</td></tr>
</tbody>
</table>

### オプションの配置（図）

![QQQ のオプションの配置](QQQ_options_chart.svg)

- 今の株価でのガンマの合計は**プラス**（+379百万ドル／1%）、ゼロガンマは **667.94**（−0.3%）。推定の幅 661.26〜674.62で、今の株価はその中（**境目**）。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/2 の満期で消える分（濃い色が残る分）。点線は 12/2 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 12/18 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 669.77 は、ゼロガンマ 668（推定の幅 661〜675）の**中（境目）**。IV の取り方で、プラスともマイナスとも言えない。12/2 の満期の後のゼロガンマは 669（−0.1%）。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>ガンマの山</td><td nowrap><b>743</b> (+11.0%)</td><td nowrap>ここまでは上げるほどディーラーのガンマ<br>（買い持ち）<br>が増え、<br>値動きが小さくなりやすい</td></tr>
<tr><td nowrap>コールの壁・次の壁・平らになる</td><td nowrap><b>720</b> (+7.5%)</td><td nowrap>建玉 139,226・<br>12/2 の満期には無い・<br>12/18 に 68%。<br>ここより上は、<br>上げてもディーラーのガンマがほとんど増えない。<br>壁の力が弱まり、<br>ニュートラルに近い</td></tr>
<tr><td nowrap>コールの壁（最大）</td><td nowrap><b>700</b> (+4.5%)</td><td nowrap>建玉 196,527・<br>12/2 の満期には無い・<br>12/18 に 53%</td></tr>
<tr><td nowrap>コールの壁・ガンマ最大（コール）</td><td nowrap><b>680</b> (+1.5%)</td><td nowrap>建玉 168,744・<br>12/2 で 1% 消える・<br>12/18 に 58%</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>669.77</b></td><td nowrap>ガンマ 境目</td></tr>
<tr><td nowrap>ゼロガンマ</td><td nowrap><b>667.94</b> (−0.3%)</td><td nowrap>割るとガンマはマイナス<br>（値動きが大きくなりやすい）。<br>推定の幅 661〜675</td></tr>
<tr><td nowrap>プットの壁・ガンマ最大（プット）</td><td nowrap><b>650</b> (−3.0%)</td><td nowrap>建玉 153,958・<br>12/2 で 3% 消える・<br>1/15 に 36%</td></tr>
<tr><td nowrap>ガンマの谷</td><td nowrap><b>613</b> (−8.5%)</td><td nowrap>マイナスが最も深い。<br>下げが加速しやすい中心</td></tr>
<tr><td nowrap>プットの壁（最大）</td><td nowrap><b>600</b> (−10.4%)</td><td nowrap>建玉 179,655・<br>12/2 で 2% 消える・<br>12/18 に 47%</td></tr>
<tr><td nowrap>プットの壁・次の支え</td><td nowrap><b>550</b> (−17.9%)</td><td nowrap>建玉 175,291・<br>12/2 の満期には無い・<br>1/15 に 42%</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: ゼロガンマの境目（661〜675）を上に抜けると、ガンマはプラスの側に入り、値動きが小さくなりやすい。最大のコールの壁 **700**（+4.5%。12/2 の満期には無い・12/18 に 53%）で止まりやすい。超えれば次の壁 **720**（+7.5%）。720（+7.5%）より上はガンマがほぼ平らで、壁の力が弱まる（ニュートラルに近い）。
- はね返された場合: 上の壁 680 の手前で止まり、下げて境目を割ると、ガンマはマイナスの側に入り、値動きが大きくなりやすい（ガンマの谷は 613）。下の支えは **650**→**600**→**550**。
- 次の満期（12/1）までの想定の幅は ±0.3%（668〜672）。最大のコールの壁 700 は幅の外・最大のプットの壁 600 は幅の外。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/2 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>720C</b> (+7.5%)</td><td nowrap>139,226</td><td nowrap><b>0%</b>（残る玉）<br>12/18 に 68%</td></tr>
<tr><td nowrap><b>700C</b> (+4.5%)</td><td nowrap>196,527</td><td nowrap><b>0%</b>（残る玉）<br>12/18 に 53%</td></tr>
<tr><td nowrap><b>680C</b> (+1.5%)</td><td nowrap>168,744</td><td nowrap><b>1%</b>（残る玉）<br>12/18 に 58%</td></tr>
<tr><td nowrap><b>650P</b> (−3.0%)</td><td nowrap>153,958</td><td nowrap><b>3%</b>（残る玉）<br>1/15 に 36%</td></tr>
<tr><td nowrap><b>600P</b> (−10.4%)</td><td nowrap>179,655</td><td nowrap><b>2%</b>（残る玉）<br>12/18 に 47%</td></tr>
<tr><td nowrap><b>550P</b> (−17.9%)</td><td nowrap>175,291</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 42%</td></tr>
</tbody>
</table>

- 12/2 の満期の後に残る最大の壁: プットの壁 600（今と同じ）・コールの壁 700（今と同じ）。
- 主な満期（12/2 を除いて、ガンマが最大の契約 12/18 680C の満期）: 12/18。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>524.78C</b> (−21.6%)</td><td nowrap>建玉 −251</td><td nowrap>コールの建玉の減少</td></tr>
<tr><td nowrap><b>660P</b> (−1.5%)</td><td nowrap>建玉 —<br>（今 78,115）<br>12/18 向き不明 33,<br>796枚 $35M</td><td nowrap>向きは不明</td></tr>
<tr><td nowrap><b>715C</b> (+6.8%)</td><td nowrap>建玉 —<br>（今 114,831）<br>12/31 買 85,<br>816枚 $22M</td><td nowrap>上げの的（コール買い）</td></tr>
<tr><td nowrap><b>675C</b> (+0.8%)</td><td nowrap>建玉 —<br>（今 59,762）<br>12/18 買 10,<br>343枚 $12M</td><td nowrap>上げの的（コール買い）</td></tr>
<tr><td nowrap><b>630P</b> (−5.9%)</td><td nowrap>建玉 —<br>（今 113,260）<br>12/31 売 17,<br>654枚 $12M</td><td nowrap>下値の防御線（プット売り）</td></tr>
<tr><td nowrap><b>670C</b> (+0.0%)</td><td nowrap>建玉 —<br>（今 94,084）<br>12/4 売 17,<br>096枚 $11M</td><td nowrap>上値の重し（コール売り）</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**ブル 🐂・強さ 中**（売買代金の 2.7%）

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **+10.9億ドル**（ブル側 +16.0億ドル・ベア側 −5.1億ドル）。代金はブル側 67.3百万ドル・ベア側 31.5百万ドル。1日の売買代金 404.9億ドル（20日の平均）
- 大口が見ている価格: 下値の防御線（プット売り） **630**（−5.9%）・上値の重し（コール売り） **670**（+0.0%）・上げの的（コール買い） **715**（+6.8%）・下げの的（プット買い） **665**（−0.7%）。大口は **630〜670** の幅とみている
- 深い ITM の大口（合計に入れない）: 3本・代金 1.4億ドル（12/31 490C売・12/31 495C（向き不明）・3/19 875P買）。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。そのまま賭けとみると −1.7億ドル 分

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>12/18 660P<br>−1.5%<br>建玉 45,709</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$35M<br>33,796枚<br>Δ —<br>IV 26%</td></tr>
<tr><td nowrap>12/31 715C<br>+6.8%<br>建玉 42,036</td><td nowrap><b>買い</b><br>上げへの賭け</td><td nowrap>$22M<br>85,816枚<br>Δ +$780M<br>IV 20%</td></tr>
<tr><td nowrap>12/18 675C<br>+0.8%<br>建玉 29,776</td><td nowrap><b>買い寄り</b><br>上げへの賭け</td><td nowrap>$12M<br>10,343枚<br>Δ +$157M<br>IV 25%</td></tr>
<tr><td nowrap>12/31 630P<br>−5.9%<br>建玉 8,082</td><td nowrap><b>売り</b><br>下値の防御線</td><td nowrap>$12M<br>17,654枚<br>Δ +$249M<br>IV 28%</td></tr>
<tr><td nowrap>12/4 670C<br>+0.0%<br>建玉 11,774</td><td nowrap><b>売り寄り</b><br>上値の重し</td><td nowrap>$11M<br>17,096枚<br>Δ −$286M<br>IV 27%</td></tr>
<tr><td nowrap>12/18 680C<br>+1.5%<br>建玉 98,575</td><td nowrap><b>買い寄り</b><br>上げへの賭け</td><td nowrap>$11M<br>11,048枚<br>Δ +$147M<br>IV 24%</td></tr>
<tr><td nowrap>3/19 630P<br>−5.9%<br>建玉 19,739</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$11M<br>5,655枚<br>Δ —<br>IV 25%</td></tr>
<tr><td nowrap>2/19 665P<br>−0.7%<br>建玉 5,356</td><td nowrap><b>買い寄り</b><br>下げへの賭け・<br>守り</td><td nowrap>$11M<br>4,134枚<br>Δ −$63M<br>IV 22%</td></tr>
<tr><td nowrap>12/18 650P<br>−3.0%<br>建玉 53,846</td><td nowrap><b>売り</b><br>下値の防御線</td><td nowrap>$10M<br>13,463枚<br>Δ +$268M<br>IV 28%</td></tr>
<tr><td nowrap>1/15 655P<br>−2.2%<br>建玉 4,869</td><td nowrap><b>買い</b><br>下げへの賭け・<br>守り</td><td nowrap>$10M<br>6,417枚<br>Δ −$163M<br>IV 24%</td></tr>
<tr><td nowrap>12/31 490C<br>−26.8%<br>建玉 1,546</td><td nowrap><b>売り寄り</b><br><b>（IV −15.4pt）</b><br>深い ITM の売り</td><td nowrap>$55M<br>3,085枚<br>Δ −$103M<br>IV 41%</td></tr>
<tr><td nowrap>12/31 495C<br>−26.1%<br>建玉 1,227</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$43M<br>2,454枚<br>Δ —<br>IV 54%</td></tr>
<tr><td nowrap>3/19 875P<br>+30.6%<br>建玉 0</td><td nowrap><b>買い寄り</b><br><b>（IV +4.9pt）</b><br>深い ITM の買い</td><td nowrap>$41M<br>2,000枚<br>Δ −$66M<br>IV 23%</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 68%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **650**（−3.0%）・600（−10.4%）・550（−17.9%）。上の重さの候補 **680**（+1.5%）・700（+4.5%）・720（+7.5%）。次の満期（12/1・0日）の想定の幅 ±0.3%（667.86〜671.68）。ガンマは境目（ゼロガンマ 667.95、推定の幅 661.26〜674.62）→ プラスともマイナスとも言えない。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>650</td><td nowrap>−3.0%</td><td nowrap>153,958</td><td nowrap>4%</td></tr>
<tr><td nowrap>620</td><td nowrap>−7.4%</td><td nowrap>148,227</td><td nowrap>4%</td></tr>
<tr><td nowrap>600</td><td nowrap>−10.4%</td><td nowrap>179,655</td><td nowrap>5%</td></tr>
<tr><td nowrap>590</td><td nowrap>−11.9%</td><td nowrap>148,376</td><td nowrap>4%</td></tr>
<tr><td nowrap>550</td><td nowrap>−17.9%</td><td nowrap>175,291</td><td nowrap>5%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>680</td><td nowrap>+1.5%</td><td nowrap>168,744</td><td nowrap>5%</td></tr>
<tr><td nowrap>700</td><td nowrap>+4.5%</td><td nowrap>196,527</td><td nowrap>6%</td></tr>
<tr><td nowrap>715</td><td nowrap>+6.8%</td><td nowrap>114,831</td><td nowrap>3%</td></tr>
<tr><td nowrap>720</td><td nowrap>+7.5%</td><td nowrap>139,226</td><td nowrap>4%</td></tr>
<tr><td nowrap>800</td><td nowrap>+19.4%</td><td nowrap>136,210</td><td nowrap>4%</td></tr>
</tbody>
</table>

**次の満期 12/1（0日）**: プットの壁 530（−20.9%）・コールの壁 670（+0.0%）・最大の痛み 655（−2.2%）・想定の幅 ±0.3%

アウト・オブ・ザ・マネーに払われた代金: プット 160.9百万ドル・コール 124.9百万ドル（プットの割合 56%）

**建玉の増減**（①の日次の記録の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>524.78C</td><td nowrap>−21.6%</td><td nowrap>−251</td><td nowrap>−13.2百万ドル</td></tr>
</tbody>
</table>

合計: プット 0・コール −13.2百万ドル（想定元本の増減）

**全体**: IV30 23%・7日 23%・期間構造 0.98・プットの割高さ +8.3pt・建玉のプット/コール 1.15

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

## TQQQ　53.12

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>コール（買う権利）</b><br><b>のほうが多い</b><br><b>（いつもとの比較はまだできない）</b><br>（プット 37%・コール 63%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>—</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>—</b><br>（前日の記録と比べられません<br>（σ を出せない日））</td></tr>
<tr><td nowrap>大きなプット</td><td nowrap>40 (−24.7%)<br>50 (−5.9%)<br>45 (−15.3%)</td></tr>
<tr><td nowrap>大きなコール☆</td><td nowrap>60 (+13.0%)<br>50 (−5.9%)<br>65 (+22.4%)</td></tr>
</tbody>
</table>

- σ: ①の毎日の記録が 3日分しかなく、σ を出せません（10日たまると出ます）。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>40</b> OTM</td><td nowrap>42,328 (<b>—</b>)</td><td nowrap>1.90M (<b>—</b>)</td></tr>
<tr><td nowrap><b>50</b> OTM</td><td nowrap>30,868 (<b>—</b>)</td><td nowrap>7.37M (<b>—</b>)</td></tr>
<tr><td nowrap><b>45</b> OTM</td><td nowrap>25,850 (<b>—</b>)</td><td nowrap>2.73M (<b>—</b>)</td></tr>
<tr><td nowrap><b>60</b> 超ITM</td><td nowrap>24,880 (<b>—</b>)</td><td nowrap>20.5M (<b>—</b>)</td></tr>
<tr><td nowrap><b>55</b> ITM</td><td nowrap>18,897 (<b>—</b>)</td><td nowrap>8.31M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

**コールの大きな建玉の枚数とお金**（数の多い側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>60</b> OTM</td><td nowrap>83,687 (<b>—</b>)</td><td nowrap>8.35M (<b>—</b>)</td></tr>
<tr><td nowrap><b>50</b> ITM</td><td nowrap>41,980 (<b>—</b>)</td><td nowrap>23.4M (<b>—</b>)</td></tr>
<tr><td nowrap><b>65</b> OTM</td><td nowrap>34,253 (<b>—</b>)</td><td nowrap>2.12M (<b>—</b>)</td></tr>
<tr><td nowrap><b>55</b> OTM</td><td nowrap>32,965 (<b>—</b>)</td><td nowrap>7.42M (<b>—</b>)</td></tr>
<tr><td nowrap><b>51</b> ITM</td><td nowrap>24,821 (<b>—</b>)</td><td nowrap>10.8M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>40</b> (−24.7%)</td><td nowrap>42,328 (13%)</td><td nowrap>12/18 $0.47</td></tr>
<tr><td nowrap><b>50</b> (−5.9%)</td><td nowrap>30,868 (10%)</td><td nowrap>12/18 $2.17</td></tr>
<tr><td nowrap><b>45</b> (−15.3%)</td><td nowrap>25,850 (8%)</td><td nowrap>12/18 $1.02</td></tr>
<tr><td nowrap><b>60</b> (+13.0%)</td><td nowrap>24,880 (8%)</td><td nowrap>12/18 $7.75</td></tr>
<tr><td nowrap><b>55</b> (+3.5%)</td><td nowrap>18,897 (6%)</td><td nowrap>12/18 $4.33</td></tr>
</tbody>
</table>

**コールの大きな建玉**（数の多い側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>60</b> (+13.0%)</td><td nowrap>83,687 (17%)</td><td nowrap>12/18 $0.82</td></tr>
<tr><td nowrap><b>50</b> (−5.9%)</td><td nowrap>41,980 (8%)</td><td nowrap>1/15 $6.85</td></tr>
<tr><td nowrap><b>65</b> (+22.4%)</td><td nowrap>34,253 (7%)</td><td nowrap>1/15 $1.06</td></tr>
<tr><td nowrap><b>55</b> (+3.5%)</td><td nowrap>32,965 (7%)</td><td nowrap>1/15 $4.08</td></tr>
<tr><td nowrap><b>51</b> (−4.0%)</td><td nowrap>24,821 (5%)</td><td nowrap>12/18 $4.57</td></tr>
</tbody>
</table>

### オプションの配置（図）

![TQQQ のオプションの配置](TQQQ_options_chart.svg)

- 今の株価でのガンマの合計は**プラス**（+32百万ドル／1%）、ゼロガンマは **45.08**（−15.1%）。推定の幅 44.2〜45.78。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/2 の満期で消える分（濃い色が残る分）。点線は 12/2 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 12/18 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 53.12 は、ゼロガンマ 45.1（推定の幅 44.2〜45.8）の**上（プラス）**。値動きが小さくなりやすい。12/2 の満期の後のゼロガンマは 44.6（−15.9%）。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>次の壁</td><td nowrap><b>70</b> (+31.8%)</td><td nowrap>建玉 43,160・<br>12/2 の満期には無い・<br>12/18 に 47%</td></tr>
<tr><td nowrap>ガンマの山</td><td nowrap><b>68.4</b> (+28.8%)</td><td nowrap>ここまでは上げるほどディーラーのガンマ<br>（買い持ち）<br>が増え、<br>値動きが小さくなりやすい</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>65</b> (+22.4%)</td><td nowrap>建玉 34,253・<br>12/2 で 1% 消える・<br>1/15 に 48%</td></tr>
<tr><td nowrap>平らになる・コールの壁（最大）・ガンマ最大（コール）</td><td nowrap><b>60.0</b> (+13.0%)</td><td nowrap>ここより上は、<br>上げてもディーラーのガンマがほとんど増えない。<br>壁の力が弱まり、<br>ニュートラルに近い。<br>建玉 83,687・<br>12/2 で 3% 消える・<br>12/18 に 33%</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>55</b> (+3.5%)</td><td nowrap>建玉 32,965・<br>12/2 で 7% 消える・<br>1/15 に 27%</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>53.12</b></td><td nowrap>ガンマ プラス</td></tr>
<tr><td nowrap>プットの壁・ガンマ最大（プット）</td><td nowrap><b>50</b> (−5.9%)</td><td nowrap>建玉 30,868・<br>12/2 で 3% 消える・<br>12/18 に 35%</td></tr>
<tr><td nowrap>プットの壁・ゼロガンマ</td><td nowrap><b>45</b> (−15.3%)</td><td nowrap>建玉 25,850・<br>12/2 で 5% 消える・<br>12/18 に 34%。<br>割るとガンマはマイナス<br>（値動きが大きくなりやすい）。<br>推定の幅 44.2〜45.8</td></tr>
<tr><td nowrap>プットの壁（最大）</td><td nowrap><b>40</b> (−24.7%)</td><td nowrap>建玉 42,328・<br>12/2 で 15% 消える・<br>12/18 に 26%</td></tr>
<tr><td nowrap>ガンマの谷</td><td nowrap><b>38.6</b> (−27.2%)</td><td nowrap>マイナスが最も深い。<br>下げが加速しやすい中心</td></tr>
<tr><td nowrap>次の支え</td><td nowrap><b>30</b> (−43.5%)</td><td nowrap>建玉 36,090・<br>12/2 で 1% 消える・<br>12/18 に 34%</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: 今はプラスのガンマの中で、上の壁までは値動きが小さくなりやすい。最大のコールの壁 **60**（+13.0%。12/2 で 3% 消える・12/18 に 33%）で止まりやすい。超えれば次の壁 **70**（+31.8%）。59.9（+12.7%）より上はガンマがほぼ平らで、壁の力が弱まる（ニュートラルに近い）。
- はね返された場合: 上の壁 55 の手前で止まり、ゼロガンマ 45.1（−15.1%）を割ると、ガンマはマイナスになり、値動きが大きくなりやすい（ガンマの谷は 38.6）。下の支えは **50**→**45**→**40**。
- 次の満期（12/2）までの想定の幅は ±3.3%（51.4〜54.9）。最大のコールの壁 60 は幅の外・最大のプットの壁 40 は幅の外。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/2 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>70C</b> (+31.8%)</td><td nowrap>43,160</td><td nowrap><b>0%</b>（残る玉）<br>12/18 に 47%</td></tr>
<tr><td nowrap><b>65C</b> (+22.4%)</td><td nowrap>34,253</td><td nowrap><b>1%</b>（残る玉）<br>1/15 に 48%</td></tr>
<tr><td nowrap><b>60C</b> (+13.0%)</td><td nowrap>83,687</td><td nowrap><b>3%</b>（残る玉）<br>12/18 に 33%</td></tr>
<tr><td nowrap><b>55C</b> (+3.5%)</td><td nowrap>32,965</td><td nowrap><b>7%</b>（残る玉）<br>1/15 に 27%</td></tr>
<tr><td nowrap><b>50P</b> (−5.9%)</td><td nowrap>30,868</td><td nowrap><b>3%</b>（残る玉）<br>12/18 に 35%</td></tr>
<tr><td nowrap><b>45P</b> (−15.3%)</td><td nowrap>25,850</td><td nowrap><b>5%</b>（残る玉）<br>12/18 に 34%</td></tr>
<tr><td nowrap><b>40P</b> (−24.7%)</td><td nowrap>42,328</td><td nowrap><b>15%</b>（残る玉）<br>12/18 に 26%</td></tr>
<tr><td nowrap><b>30P</b> (−43.5%)</td><td nowrap>36,090</td><td nowrap><b>1%</b>（残る玉）<br>12/18 に 34%</td></tr>
</tbody>
</table>

- 12/2 の満期の後に残る最大の壁: プットの壁 40（今と同じ）・コールの壁 60（今と同じ）。
- 主な満期（12/2 を除いて、ガンマが最大の契約 12/18 60C の満期）: 12/18。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>60C</b>★ (+13.0%)</td><td nowrap>建玉 +4,368（今 83,687）<br>3/19 買 1,413枚 $0.7M</td><td nowrap>上げの的<br>（コール買い）</td></tr>
<tr><td nowrap><b>52C</b> (−2.1%)</td><td nowrap>建玉 +2,448（今 13,352）<br>12/4 売 2,375枚 $0.5M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>50C</b> (−5.9%)</td><td nowrap>建玉 +1,886（今 41,980）<br>12/18 売 1,581枚 $0.8M<br>12/4 売 1,722枚 $0.6M<br>1/15 買 750枚 $0.5M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>55C</b>★ (+3.5%)</td><td nowrap>建玉 +7,302（今 32,965）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>56C</b> (+5.4%)</td><td nowrap>建玉 +5,836（今 13,488）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>50P</b>★ (−5.9%)</td><td nowrap>建玉 +4,038（今 30,868）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**はっきりしない**（ブルとベアが拮抗（差は合計の 8%）） — TQQQ はレバ3倍。ナスダック100に直すと **はっきりしない**

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **−2.3百万ドル**（ブル側 +12.8百万ドル・ベア側 −15.2百万ドル）。代金はブル側 2.1百万ドル・ベア側 2.9百万ドル。1日の売買代金 61.0億ドル（20日の平均）
- 大口が見ている価格: 下値の防御線（プット売り） **50**（−5.9%）・上げの的（コール買い） **60**（+13.0%）・下げの的（プット買い） **41**（−22.8%）
- 深い ITM の大口（合計に入れない）: 3本・代金 2.3百万ドル（1/15 18.5C（向き不明）・1/15 76P（向き不明）・1/15 15.5C（向き不明））。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。向きは分からない

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>12/18 50C<br>−5.9%<br>建玉 4,629</td><td nowrap><b>売り寄り</b><br>上値の重し<br>（ITM）</td><td nowrap>$0.8M<br>1,581枚<br>Δ −$2.8M<br>IV 77%</td></tr>
<tr><td nowrap>3/19 60C<br>+13.0%<br>建玉 5,296</td><td nowrap><b>買い寄り</b><br><b>（IV +2.9pt）</b><br>上げへの賭け</td><td nowrap>$0.7M<br>1,413枚<br>Δ +$1.6M<br>IV 64%</td></tr>
<tr><td nowrap>12/4 50C<br>−5.9%<br>建玉 5,189</td><td nowrap><b>売り寄り</b><br><b>（IV −3.3pt）</b><br>上値の重し<br>（ITM）</td><td nowrap>$0.6M<br>1,722枚<br>Δ −$3.6M<br>IV 86%</td></tr>
<tr><td nowrap>12/4 52C<br>−2.1%<br>建玉 2,986</td><td nowrap><b>売り寄り</b><br>上値の重し<br>（ITM）</td><td nowrap>$0.5M<br>2,375枚<br>Δ −$4.0M<br>IV 81%</td></tr>
<tr><td nowrap>1/15 50C<br>−5.9%<br>建玉 18,351</td><td nowrap><b>買い寄り</b><br><b>（IV +1.5pt）</b><br>上げへの賭け<br>（ITM）</td><td nowrap>$0.5M<br>750枚<br>Δ +$1.3M<br>IV 71%</td></tr>
<tr><td nowrap>12/4 51C<br>−4.0%<br>建玉 2,305</td><td nowrap><b>売り寄り</b><br><b>（IV −2.6pt）</b><br>上値の重し<br>（ITM）</td><td nowrap>$0.5M<br>1,692枚<br>Δ −$3.2M<br>IV 84%</td></tr>
<tr><td nowrap>1/15 50P<br>−5.9%<br>建玉 9,300</td><td nowrap><b>売り</b><br>下値の防御線</td><td nowrap>$0.5M<br>1,255枚<br>Δ +$2.4M<br>IV 72%</td></tr>
<tr><td nowrap>3/19 41P<br>−22.8%<br>建玉 72</td><td nowrap><b>買い</b><br>下げへの賭け・<br>守り</td><td nowrap>$0.5M<br>1,432枚<br>Δ −$1.6M<br>IV 78%</td></tr>
<tr><td nowrap>12/4 52P<br>−2.1%<br>建玉 988</td><td nowrap><b>売り</b><br>下値の防御線</td><td nowrap>$0.4M<br>3,753枚<br>Δ +$7.6M<br>IV 87%</td></tr>
<tr><td nowrap>12/4 53C<br>−0.2%<br>建玉 5,526</td><td nowrap><b>中間</b><br>向きは不明</td><td nowrap>$0.4M<br>2,639枚<br>Δ —<br>IV 78%</td></tr>
<tr><td nowrap>1/15 18.5C<br>−65.2%<br>建玉 0</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$0.9M<br>180枚<br>Δ —<br>IV —</td></tr>
<tr><td nowrap>1/15 76P<br>+43.1%<br>建玉 858</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$0.7M<br>310枚<br>Δ —<br>IV 79%</td></tr>
<tr><td nowrap>1/15 15.5C<br>−70.8%<br>建玉 463</td><td nowrap><b>不明</b><br>向きは不明</td><td nowrap>$0.6M<br>102枚<br>Δ —<br>IV —</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 92%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **50**（−5.9%）・45（−15.3%）・40（−24.7%）。上の重さの候補 **55**（+3.5%）・60（+13.0%）・65（+22.4%）。既に割れたプットの壁 60（+13.0%）。次の満期（12/2・1日）の想定の幅 ±3.3%（51.38〜54.86）。ガンマはプラス側（ゼロガンマ 45.07）→ 値動きが小さくなりやすい。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>50</td><td nowrap>−5.9%</td><td nowrap>30,868</td><td nowrap>10%</td></tr>
<tr><td nowrap>48</td><td nowrap>−9.6%</td><td nowrap>12,293</td><td nowrap>4%</td></tr>
<tr><td nowrap>45</td><td nowrap>−15.3%</td><td nowrap>25,850</td><td nowrap>8%</td></tr>
<tr><td nowrap>42</td><td nowrap>−20.9%</td><td nowrap>8,356</td><td nowrap>3%</td></tr>
<tr><td nowrap>40</td><td nowrap>−24.7%</td><td nowrap>42,328</td><td nowrap>13%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>55</td><td nowrap>+3.5%</td><td nowrap>32,965</td><td nowrap>7%</td></tr>
<tr><td nowrap>57</td><td nowrap>+7.3%</td><td nowrap>15,961</td><td nowrap>3%</td></tr>
<tr><td nowrap>60</td><td nowrap>+13.0%</td><td nowrap>83,687</td><td nowrap>17%</td></tr>
<tr><td nowrap>63</td><td nowrap>+18.6%</td><td nowrap>14,267</td><td nowrap>3%</td></tr>
<tr><td nowrap>65</td><td nowrap>+22.4%</td><td nowrap>34,253</td><td nowrap>7%</td></tr>
</tbody>
</table>

**次の満期 12/2（1日）**: プットの壁 40（−24.7%）・コールの壁 60（+13.0%）・最大の痛み 48（−9.6%）・想定の幅 ±3.3%

アウト・オブ・ザ・マネーに払われた代金: プット 6.5百万ドル・コール 7.4百万ドル（プットの割合 47%）

**建玉の増減**（前回のオプション分析の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>55C</td><td nowrap>+3.5%</td><td nowrap>+7,302</td><td nowrap>40.2百万ドル</td></tr>
<tr><td nowrap>56C</td><td nowrap>+5.4%</td><td nowrap>+5,836</td><td nowrap>32.7百万ドル</td></tr>
<tr><td nowrap>60C</td><td nowrap>+13.0%</td><td nowrap>+4,368</td><td nowrap>26.2百万ドル</td></tr>
<tr><td nowrap>55P</td><td nowrap>+3.5%</td><td nowrap>−571</td><td nowrap>−3.1百万ドル</td></tr>
<tr><td nowrap>61C</td><td nowrap>+14.8%</td><td nowrap>−276</td><td nowrap>−1.7百万ドル</td></tr>
</tbody>
</table>

合計: プット 118.8百万ドル・コール 232.7百万ドル（想定元本の増減）

**全体**: IV30 69%・7日 71%・期間構造 1.03・プットの割高さ +7.6pt・建玉のプット/コール 0.57

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

## SQQQ　41.88

米国 12/01 14:51（取引時間中）・直近の取引日 12/1・板 Yahoo

### 結論

<table>
<thead><tr><th nowrap>問い</th><th nowrap>答え</th></tr></thead>
<tbody>
<tr><td nowrap>建玉の偏り</td><td nowrap><b>コール（買う権利）</b><br><b>のほうが多い</b><br><b>（いつもとの比較はまだできない）</b><br>（プット 39%・コール 61%）</td></tr>
<tr><td nowrap>σ（側）</td><td nowrap><b>—</b></td></tr>
<tr><td nowrap>前日から</td><td nowrap><b>—</b><br>（前日の記録と比べられません<br>（σ を出せない日））</td></tr>
<tr><td nowrap>大きなプット</td><td nowrap>30 (−28.4%)<br>40 (−4.5%)<br>32 (−23.6%)</td></tr>
<tr><td nowrap>大きなコール☆</td><td nowrap>50 (+19.4%)<br>35 (−16.4%)<br>45 (+7.4%)</td></tr>
</tbody>
</table>

- σ: ①の毎日の記録が 3日分しかなく、σ を出せません（10日たまると出ます）。
- 大きなプット・コールの印: ★ 偏っている側、☆ 偏りは小さいが数の多い側。『○/○』は、枚数/金額（建玉 × 値段 × 100）が過去30日の平常の何倍か。
- 偏りの物差し: 満期まで 3〜75日の全ての建玉（①の毎日の記録と同じ）。建玉には買い手と売り手が同じ数だけいるので、偏りはコールとプットの数で見ています。

**プットの大きな建玉の枚数とお金**（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>30</b> OTM</td><td nowrap>19,060 (<b>—</b>)</td><td nowrap>0.40M (<b>—</b>)</td></tr>
<tr><td nowrap><b>40</b> OTM</td><td nowrap>14,299 (<b>—</b>)</td><td nowrap>3.79M (<b>—</b>)</td></tr>
<tr><td nowrap><b>32</b> OTM</td><td nowrap>8,305 (<b>—</b>)</td><td nowrap>0.21M (<b>—</b>)</td></tr>
<tr><td nowrap><b>35</b> OTM</td><td nowrap>8,096 (<b>—</b>)</td><td nowrap>0.76M (<b>—</b>)</td></tr>
<tr><td nowrap><b>33</b> OTM</td><td nowrap>5,617 (<b>—</b>)</td><td nowrap>0.23M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

**コールの大きな建玉の枚数とお金**（数の多い側）（建玉の多い順。( ) は過去30日の平常の何倍か）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>枚数 (倍)</th><th nowrap>金額 (倍)</th></tr></thead>
<tbody>
<tr><td nowrap><b>50</b> OTM</td><td nowrap>19,473 (<b>—</b>)</td><td nowrap>2.39M (<b>—</b>)</td></tr>
<tr><td nowrap><b>35</b> 超ITM</td><td nowrap>14,172 (<b>—</b>)</td><td nowrap>10.5M (<b>—</b>)</td></tr>
<tr><td nowrap><b>45</b> OTM</td><td nowrap>11,224 (<b>—</b>)</td><td nowrap>2.04M (<b>—</b>)</td></tr>
<tr><td nowrap><b>40</b> ITM</td><td nowrap>10,987 (<b>—</b>)</td><td nowrap>4.39M (<b>—</b>)</td></tr>
<tr><td nowrap><b>48</b> OTM</td><td nowrap>8,556 (<b>—</b>)</td><td nowrap>0.90M (<b>—</b>)</td></tr>
</tbody>
</table>

- 平常を決める記録がまだありません（①の毎日の記録がたまると、平常比が出ます）。

- 枚数の平常比は同じ側・同じ順位（過去の各日の、枚数が同じ順位の建玉）、金額の平常比は同じ側の過去の大きな建玉（各日の上位5本）と比べた倍率。▲▲ 30日で最多・▲ 多い（上位25%）・▼ 少ない（下位25%）・▼▼ 30日で最少。印が無ければ平常並み。建玉の合計も▲なら、満期（特に3・6・9・12月の第3金曜）に向けて全体が増えている分を差し引いて見てください。金額は建玉 × 値段 × 100（ITM は本質的な価値を含む。今の板）。

**プットの大きな建玉**（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>30</b> (−28.4%)</td><td nowrap>19,060 (20%)</td><td nowrap>1/15 $0.23</td></tr>
<tr><td nowrap><b>40</b> (−4.5%)</td><td nowrap>14,299 (15%)</td><td nowrap>1/15 $3.25</td></tr>
<tr><td nowrap><b>32</b> (−23.6%)</td><td nowrap>8,305 (9%)</td><td nowrap>12/18 $0.23</td></tr>
<tr><td nowrap><b>35</b> (−16.4%)</td><td nowrap>8,096 (9%)</td><td nowrap>1/15 $1.10</td></tr>
<tr><td nowrap><b>33</b> (−21.2%)</td><td nowrap>5,617 (6%)</td><td nowrap>1/15 $0.58</td></tr>
</tbody>
</table>

**コールの大きな建玉**（数の多い側）（45日以内の満期・株価の ±30% の行使価格。建玉の多い順。値段は1株あたり）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>建玉（割合）</th><th nowrap>満期・値段</th></tr></thead>
<tbody>
<tr><td nowrap><b>50</b> (+19.4%)</td><td nowrap>19,473 (16%)</td><td nowrap>1/15 $2.06</td></tr>
<tr><td nowrap><b>35</b> (−16.4%)</td><td nowrap>14,172 (12%)</td><td nowrap>12/18 $7.35</td></tr>
<tr><td nowrap><b>45</b> (+7.4%)</td><td nowrap>11,224 (10%)</td><td nowrap>1/15 $3.05</td></tr>
<tr><td nowrap><b>40</b> (−4.5%)</td><td nowrap>10,987 (9%)</td><td nowrap>12/18 $3.65</td></tr>
<tr><td nowrap><b>48</b> (+14.6%)</td><td nowrap>8,556 (7%)</td><td nowrap>12/18 $1.16</td></tr>
</tbody>
</table>

### オプションの配置（図）

![SQQQ のオプションの配置](SQQQ_options_chart.svg)

- 今の株価でのガンマの合計は**プラス**（+5百万ドル／1%）、ゼロガンマは **34.16**（−18.4%）。推定の幅 33.82〜35.4。
- 上の段: 株価がその値になったときの、ディーラーのガンマの合計（赤い点線がゼロガンマ）。赤い背景（マイナス）の価格帯では、ディーラーが下げで売り・上げで買うので値動きが大きくなりやすく、緑の背景（プラス）では小さくなりやすい。
- 中の段: 行使価格ごとのガンマ（コールは上、プットは下）。下の段: 行使価格ごとの建玉（45日以内の満期）と、プットの壁・コールの壁（灰色の点線）。黒い線が今の株価。
- 薄い色は 12/4 の満期で消える分（濃い色が残る分）。点線は 12/4 の満期の後のガンマの合計（IV・株価は今のまま）。4段目は、主な満期 1/15 だけのガンマ。

### 道筋（上と下の関門）

- 今の株価 41.88 は、ゼロガンマ 34.2（推定の幅 33.8〜35.4）の**上（プラス）**。値動きが小さくなりやすい。

<table>
<thead><tr><th nowrap>関門</th><th nowrap>価格（距離）</th><th nowrap>中身</th></tr></thead>
<tbody>
<tr><td nowrap>次の壁</td><td nowrap><b>55</b> (+31.3%)</td><td nowrap>建玉 21,637・<br>12/4 で 14% 消える・<br>1/15 に 48%</td></tr>
<tr><td nowrap>ガンマの山</td><td nowrap><b>53.1</b> (+26.8%)</td><td nowrap>ここまでは上げるほどディーラーのガンマ<br>（買い持ち）<br>が増え、<br>値動きが小さくなりやすい</td></tr>
<tr><td nowrap>コールの壁（最大）・ガンマ最大（コール）</td><td nowrap><b>50</b> (+19.4%)</td><td nowrap>建玉 19,473・<br>12/4 で 18% 消える・<br>1/15 に 41%</td></tr>
<tr><td nowrap>平らになる</td><td nowrap><b>49.1</b> (+17.3%)</td><td nowrap>ここより上は、<br>上げてもディーラーのガンマがほとんど増えない。<br>壁の力が弱まり、<br>ニュートラルに近い</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>48</b> (+14.6%)</td><td nowrap>建玉 8,556・<br>12/4 で 18% 消える・<br>12/18 に 71%</td></tr>
<tr><td nowrap>コールの壁</td><td nowrap><b>45</b> (+7.4%)</td><td nowrap>建玉 11,224・<br>12/4 で 27% 消える・<br>1/15 に 34%</td></tr>
<tr><td nowrap><b>今</b></td><td nowrap><b>41.88</b></td><td nowrap>ガンマ プラス</td></tr>
<tr><td nowrap>プットの壁・ガンマ最大（プット）</td><td nowrap><b>40</b> (−4.5%)</td><td nowrap>建玉 14,299・<br>12/4 で 9% 消える・<br>1/15 に 63%</td></tr>
<tr><td nowrap>ゼロガンマ</td><td nowrap><b>34.16</b> (−18.4%)</td><td nowrap>割るとガンマはマイナス<br>（値動きが大きくなりやすい）。<br>推定の幅 33.8〜35.4</td></tr>
<tr><td nowrap>プットの壁</td><td nowrap><b>32</b> (−23.6%)</td><td nowrap>建玉 8,305・<br>12/4 の満期には無い・<br>12/18 に 87%</td></tr>
<tr><td nowrap>プットの壁（最大）</td><td nowrap><b>30</b> (−28.4%)</td><td nowrap>建玉 19,060・<br>12/4 の満期には無い・<br>1/15 に 89%</td></tr>
<tr><td nowrap>ガンマの谷</td><td nowrap><b>27.8</b> (−33.7%)</td><td nowrap>マイナスが最も深い。<br>下げが加速しやすい中心</td></tr>
</tbody>
</table>

**2つの筋書き**（壁の配置からの読み。確率ではありません）

- 上に抜けた場合: 今はプラスのガンマの中で、上の壁までは値動きが小さくなりやすい。最大のコールの壁 **50**（+19.4%。12/4 で 18% 消える・1/15 に 41%）で止まりやすい。超えれば次の壁 **55**（+31.3%）。49.1（+17.3%）より上はガンマがほぼ平らで、壁の力が弱まる（ニュートラルに近い）。
- はね返された場合: 上の壁 45 の手前で止まり、ゼロガンマ 34.2（−18.4%）を割ると、ガンマはマイナスになり、値動きが大きくなりやすい（ガンマの谷は 27.8）。下の支えは **40**→**32**→**30**。
- 次の満期（12/4）までの想定の幅は ±6.0%（39.4〜44.4）。最大のコールの壁 50 は幅の外・最大のプットの壁 30 は幅の外。
- ガンマは値動きの大きさの目安で、上げ・下げの向きは分かりません（第105回）。

**満期の内訳**（壁の建玉のうち、次の満期 12/4 で消える分。45日以内の満期）

<table>
<thead><tr><th nowrap>壁</th><th nowrap>建玉</th><th nowrap>消える分・<br>残る主な満期</th></tr></thead>
<tbody>
<tr><td nowrap><b>55C</b> (+31.3%)</td><td nowrap>21,637</td><td nowrap><b>14%</b>（残る玉）<br>1/15 に 48%</td></tr>
<tr><td nowrap><b>50C</b> (+19.4%)</td><td nowrap>19,473</td><td nowrap><b>18%</b>（残る玉）<br>1/15 に 41%</td></tr>
<tr><td nowrap><b>48C</b> (+14.6%)</td><td nowrap>8,556</td><td nowrap><b>18%</b>（残る玉）<br>12/18 に 71%</td></tr>
<tr><td nowrap><b>45C</b> (+7.4%)</td><td nowrap>11,224</td><td nowrap><b>27%</b>（残る玉）<br>1/15 に 34%</td></tr>
<tr><td nowrap><b>40P</b> (−4.5%)</td><td nowrap>14,299</td><td nowrap><b>9%</b>（残る玉）<br>1/15 に 63%</td></tr>
<tr><td nowrap><b>32P</b> (−23.6%)</td><td nowrap>8,305</td><td nowrap><b>0%</b>（残る玉）<br>12/18 に 87%</td></tr>
<tr><td nowrap><b>30P</b> (−28.4%)</td><td nowrap>19,060</td><td nowrap><b>0%</b>（残る玉）<br>1/15 に 89%</td></tr>
</tbody>
</table>

- 12/4 の満期の後に残る最大の壁: プットの壁 30（今と同じ）・コールの壁 50（今と同じ）。
- 主な満期（12/4 を除いて、ガンマが最大の契約 1/15 40P の満期）: 1/15。図の4段目に、この満期だけのガンマを出しています。

**壁の動き**（建玉の増減と、今日の大口）

<table>
<thead><tr><th nowrap>契約</th><th nowrap>建玉の増減・大口</th><th nowrap>見立て</th></tr></thead>
<tbody>
<tr><td nowrap><b>50C</b>★ (+19.4%)</td><td nowrap>建玉 +2,801（今 19,473）<br>3/19 買 717枚 $0.3M<br>12/18 売 2,111枚 $0.2M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>45C</b>★ (+7.4%)</td><td nowrap>建玉 +2,016（今 11,224）<br>12/4 売 4,884枚 $0.2M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>40C</b> (−4.5%)</td><td nowrap>建玉 +545（今 10,987）<br>1/15 売 627枚 $0.3M</td><td nowrap>上の壁の建設・<br>増強<br>（コール売り）</td></tr>
<tr><td nowrap><b>44P</b> (+5.1%)</td><td nowrap>建玉 +136（今 1,463）<br>12/18 買 426枚 $0.2M</td><td nowrap>下げの的・守り<br>（プット買い）</td></tr>
<tr><td nowrap><b>44C</b> (+5.1%)</td><td nowrap>建玉 +1,050（今 2,481）</td><td nowrap>コールの建玉の増加<br>（売り買いは不明）</td></tr>
<tr><td nowrap><b>35P</b> (−16.4%)</td><td nowrap>建玉 +828（今 8,096）</td><td nowrap>プットの建玉の増加<br>（売り買いは不明）</td></tr>
</tbody>
</table>

- 建玉の増減は前回の記録（11/30）から今の板まで（建玉は前の営業日の引けの数）。大口は直近の取引日（12/1）の、代金の多い契約（opt_flow の推定）。その日の取引が建玉に出るのは次の営業日なので、2つを続けて見ます。★は建玉の壁（上位3本）。コール売りなら、ディーラーはそのコールを買い持ちになり、その価格の近くで値動きを抑える向きに売り買いする（壁が厚くなる）とみます。

### 大口の賭け（推定）

**ベア 🐻・強さ 小**（売買代金の 0.1%） — SQQQ は逆レバ3倍。ナスダック100に直すと **ブル 🐂**

- 大口のデルタ換算（株を何ドル分買った・売ったのと同じ向きか）: 差 **−4.1百万ドル**（ブル側 +5.5百万ドル・ベア側 −9.6百万ドル）。代金はブル側 0.7百万ドル・ベア側 1.1百万ドル。1日の売買代金 32.1億ドル（20日の平均）
- 大口が見ている価格: 上値の重し（コール売り） **45**（+7.4%）・上げの的（コール買い） **50**（+19.4%）
- 深い ITM の大口（合計に入れない）: 3本・代金 3.4百万ドル（12/18 58P売・1/15 68P売・12/18 65P売）。株と組み合わせた取引（配当の裁定・乗り換えなど）のことが多い。そのまま賭けとみると +3.6百万ドル 分

<table>
<thead><tr><th nowrap>契約</th><th nowrap>推定・意味</th><th nowrap>代金・枚数</th></tr></thead>
<tbody>
<tr><td nowrap>3/19 50C<br>+19.4%<br>建玉 1,963</td><td nowrap><b>買い寄り</b><br><b>（IV +3.5pt）</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.3M<br>717枚<br>Δ +$0.6M<br>IV 80%</td></tr>
<tr><td nowrap>1/15 40C<br>−4.5%<br>建玉 4,334</td><td nowrap><b>売り</b><br>上値の重し<br>（ITM）<br>（原指数には逆）</td><td nowrap>$0.3M<br>627枚<br>Δ −$1.6M<br>IV 66%</td></tr>
<tr><td nowrap>12/4 45C<br>+7.4%<br>建玉 3,070</td><td nowrap><b>売り</b><br>上値の重し<br>（原指数には逆）</td><td nowrap>$0.2M<br>4,884枚<br>Δ −$4.4M<br>IV 96%</td></tr>
<tr><td nowrap>12/18 50C<br>+19.4%<br>建玉 5,722</td><td nowrap><b>売り寄り</b><br>上値の重し<br>（原指数には逆）</td><td nowrap>$0.2M<br>2,111枚<br>Δ −$0.9M<br>IV 92%</td></tr>
<tr><td nowrap>12/18 44P<br>+5.1%<br>建玉 454</td><td nowrap><b>買い</b><br>下げへの賭け・<br>守り（ITM）<br>（原指数には逆）</td><td nowrap>$0.2M<br>426枚<br>Δ −$1.1M<br>IV 73%</td></tr>
<tr><td nowrap>12/18 45C<br>+7.4%<br>建玉 3,399</td><td nowrap><b>買い</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.2M<br>894枚<br>Δ +$1.4M<br>IV 82%</td></tr>
<tr><td nowrap>12/4 44C<br>+5.1%<br>建玉 1,114</td><td nowrap><b>買い</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.1M<br>2,298枚<br>Δ +$2.8M<br>IV 91%</td></tr>
<tr><td nowrap>1/15 55C<br>+31.3%<br>建玉 10,379</td><td nowrap><b>売り寄り</b><br>上値の重し<br>（原指数には逆）</td><td nowrap>$0.1M<br>887枚<br>Δ −$0.4M<br>IV 87%</td></tr>
<tr><td nowrap>12/18 44C<br>+5.1%<br>建玉 822</td><td nowrap><b>売り</b><br>上値の重し<br>（原指数には逆）</td><td nowrap>$0.1M<br>625枚<br>Δ −$1.1M<br>IV 81%</td></tr>
<tr><td nowrap>12/11 45C<br>+7.4%<br>建玉 640</td><td nowrap><b>買い寄り</b><br>上げへの賭け<br>（原指数には逆）</td><td nowrap>$0.1M<br>1,033枚<br>Δ +$0.7M<br>IV 85%</td></tr>
<tr><td nowrap>12/18 58P<br>+38.5%<br>建玉 913</td><td nowrap><b>売り寄り</b><br><b>（IV −12.3pt）</b><br>深い ITM の売り</td><td nowrap>$2.4M<br>1,504枚<br>Δ +$2.8M<br>IV 108%</td></tr>
<tr><td nowrap>1/15 68P<br>+62.4%<br>建玉 412</td><td nowrap><b>売り寄り</b><br><b>（IV −37.8pt）</b><br>深い ITM の売り</td><td nowrap>$0.6M<br>240枚<br>Δ +$0.5M<br>IV 83%</td></tr>
<tr><td nowrap>12/18 65P<br>+55.2%<br>建玉 165</td><td nowrap><b>売り寄り</b><br><b>（IV −33.3pt）</b><br>深い ITM の売り</td><td nowrap>$0.3M<br>150枚<br>Δ +$0.3M<br>IV 103%</td></tr>
</tbody>
</table>

推定の向きは最後の約定の位置（売り気配で約定＝買い）と、前回の実行からの IV の上下から。買い・売りの分かる大口は代金の 100%。誰の取引かは分かりません。表の『代金・枚数』は、代金・その日の出来高・Δ（デルタ換算。株を何ドル分買った＋・売った−のと同じ向きか）・IV。

### 詳しく

**まとめ**: 下の支えの候補 **40**（−4.5%）・32（−23.6%）・30（−28.4%）。上の重さの候補 **45**（+7.4%）・48（+14.6%）・50（+19.4%）。次の満期（12/4・3日）の想定の幅 ±6.0%（39.38〜44.39）。ガンマはプラス側（ゼロガンマ 34.16）→ 値動きが小さくなりやすい。

**下の支えの候補**（プットの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>40</td><td nowrap>−4.5%</td><td nowrap>14,299</td><td nowrap>15%</td></tr>
<tr><td nowrap>35</td><td nowrap>−16.4%</td><td nowrap>8,096</td><td nowrap>9%</td></tr>
<tr><td nowrap>33</td><td nowrap>−21.2%</td><td nowrap>5,617</td><td nowrap>6%</td></tr>
<tr><td nowrap>32</td><td nowrap>−23.6%</td><td nowrap>8,305</td><td nowrap>9%</td></tr>
<tr><td nowrap>30</td><td nowrap>−28.4%</td><td nowrap>19,060</td><td nowrap>20%</td></tr>
</tbody>
</table>

**上の重さの候補**（コールの建玉。45日以内の満期の合計）

<table>
<thead><tr><th nowrap>価格</th><th nowrap>距離</th><th nowrap>建玉</th><th nowrap>割合</th></tr></thead>
<tbody>
<tr><td nowrap>42</td><td nowrap>+0.3%</td><td nowrap>4,016</td><td nowrap>3%</td></tr>
<tr><td nowrap>43</td><td nowrap>+2.7%</td><td nowrap>3,203</td><td nowrap>3%</td></tr>
<tr><td nowrap>45</td><td nowrap>+7.4%</td><td nowrap>11,224</td><td nowrap>10%</td></tr>
<tr><td nowrap>48</td><td nowrap>+14.6%</td><td nowrap>8,556</td><td nowrap>7%</td></tr>
<tr><td nowrap>50</td><td nowrap>+19.4%</td><td nowrap>19,473</td><td nowrap>16%</td></tr>
</tbody>
</table>

**次の満期 12/4（3日）**: プットの壁 36（−14.0%）・コールの壁 50（+19.4%）・最大の痛み 43（+2.7%）・想定の幅 ±6.0%

アウト・オブ・ザ・マネーに払われた代金: プット 0.4百万ドル・コール 3.2百万ドル（プットの割合 12%）

**建玉の増減**（前回のオプション分析の 11/30 → 今の板。45日以内の満期）

<table>
<thead><tr><th nowrap>行使価格</th><th nowrap>距離</th><th nowrap>増減</th><th nowrap>想定元本</th></tr></thead>
<tbody>
<tr><td nowrap>50C</td><td nowrap>+19.4%</td><td nowrap>+2,801</td><td nowrap>14.0百万ドル</td></tr>
<tr><td nowrap>45C</td><td nowrap>+7.4%</td><td nowrap>+2,016</td><td nowrap>9.1百万ドル</td></tr>
<tr><td nowrap>44C</td><td nowrap>+5.1%</td><td nowrap>+1,050</td><td nowrap>4.6百万ドル</td></tr>
<tr><td nowrap>54C</td><td nowrap>+28.9%</td><td nowrap>−101</td><td nowrap>−0.5百万ドル</td></tr>
<tr><td nowrap>49P</td><td nowrap>+17.0%</td><td nowrap>−68</td><td nowrap>−0.3百万ドル</td></tr>
</tbody>
</table>

合計: プット 17.4百万ドル・コール 53.0百万ドル（想定元本の増減）

**全体**: IV30 72%・7日 78%・期間構造 1.08（目先の不安が強い）・プットの割高さ −5.1pt・建玉のプット/コール 0.63

**過去の検証**: 未検証（第190回で、2008〜2025年の QQQ・SPY・NVDA・AVGO・AMD・QCOM・TXN の板で確かめ中）。それまでは、下の目安は過去の効きが確かめられていない参考の値です。

### 見方

- 結論の『偏り』: 満期まで3〜75日の全ての建玉の、プット（売る権利）とコール（買う権利）の数。建玉には買い手と売り手が同じ数だけいるので、『買いと売り』の偏りは、コールとプットの数で見る（誰が買い手かは無料の板では分からない）。
- 結論の『σ』: 今の log（プット÷コール）が、①の毎日の記録（崩れた板の日を除く）の平均から、標準偏差の何倍ずれているか。1σ 以上で『偏っている』、2σ 以上で『大きく偏っている』。『プット側に 1.2σ』は、いつもよりプットが多いこと。記録は 2026-10 から貯めているので、60日たまるまでは目安。
- 結論の『前日からの動き』: 前日（判定日より前の、いちばん新しい記録の日）の偏りを同じ物差し（同じ平均と標準偏差）で測り、今との差。『コール側へ 0.8σ』は、前日よりコールが増えた（プットが減った）向きに 0.8σ 動いたこと。前の記録が7日より前なら、その旨を書く。
- 結論の『大きな建玉の価格』: プット・コールそれぞれの、建玉の多い行使価格（v5 から両方。偏っている側、偏りが1σ 未満の日は数の多い側に印）。45日以内の満期・株価の ±30%（壁と同じ範囲）。『その値段』は、その行使価格で建玉が最も多い満期の契約の、今の値段（買い・売りの気配の中値。無ければ最後の約定値）。
- 結論の『大きな建玉のお金』: 建玉（枚）× 今の値段 × 100（1枚は100株）。行使価格ごとに45日以内の満期を合計（opt_money.py）。X などに流れる大口の投稿と同じ数え方で、ITM（イン・ザ・マネー）の建玉は本質的な価値（株価が動いて増えた分）を含む。超ITM は10% 以上 ITM、ATM は株価の ±1% 以内。建玉には買い手と売り手が同じ数だけいるので、買いか売りかは分からない。
- 結論の『平常比』: 判定日より前の30日（暦日）の、同じ側（コール／プット）の大きな建玉（各日の、枚数の多い上位5本。①の毎日の記録）と比べた倍率。枚数は同じ順位と比べる（1番目は、過去の各日の1番目の中央値と。1番目はいつも大きいため）。金額は、過去の大きな建玉の金額（30日 × 5本）の中央値と比べる（順位で比べると ITM と OTM が入れ替わって値がぶれるため）。▲▲ は平常の最大を超える、▲ は上位25%、▼ は下位25%、▼▼ は平常の最小を下回る。記録は 2026-11-20 から。それより前（11/6〜11/19）は、①の建玉の記録と IV から値段を推定して埋めた。
- 建玉の壁: 45日以内の満期の、行使価格ごとの建玉の合計（opt_levels.py。過去の検証と同じ定義）。
- 想定の幅: 次の満期の、今の株価に最も近い行使価格のコール＋プットの値段 ÷ 株価。市場がその満期までに見込む動きの目安。
- ガンマ: コールの建玉はディーラーの買い持ち、プットの建玉は売り持ちと仮定。マイナス側は「下げで売り・上げで買う」になり、値動きが大きくなりやすい（第105回: 動きの大きさは分かるが、向きは分からない）。
- 図（オプションの配置）: ガンマは opt_features.py の GEX と同じ定義（コールの建玉はディーラーの買い持ち、プットは売り持ちと仮定。1契約のガンマ × 建玉 × 100株 × 株価² × 1%。株価が1%動いたときにディーラーが売り買いする額、百万ドル。満期は1〜120日）。上の段は、株価がその値になったときの合計（IV と建玉は今のまま）。ゼロガンマより下の価格帯はマイナスで、値動きが大きくなりやすい（向きは分からない）。板が崩れている日は、①の毎日の記録の IV（7日・30日・90% の行使価格の割高さ）から IV を近似するので、形の目安として見る。
- 板の出どころ: Yahoo。日本時間の昼〜夕方（米国の深夜〜朝）は気配が0になって崩れるため、同じ取引日の前回の有効な実行の結果を載せる（一覧の＊。④は毎朝 6:40・11:40 に自動で実行）。
- 大口の賭け（v6、opt_flow.py）: 直近の取引日の、代金（出来高 × 値段 × 100）の多い上位10契約（深い ITM を除く。代金5万ドル以上）と、深い ITM の上位3契約。満期まで2日以上（0〜1日の満期は、その日のうちの短い売買が多いので除く）。買い・売りは、最後の約定の値段が売り気配に近い（買い）か買い気配に近い（売り）かで推定する（0.8 以上・0.2 以下。0.65〜0.8・0.2〜0.35 は『寄り』で重み半分）。中間・気配なしのときは、前回の実行からの IV の上下（その銘柄の全体の上下を引いた分）が ±1.5pt 以上なら『寄り』とする。無料の板には約定ごとの記録が無く、最後の1回で代表させているので、その日全体の向きとずれることがある。誰の取引か（ヘッジファンドか）は分からない。
- 大口の『デルタ換算』: デルタ × 枚数 × 100株 × 株価。株を何ドル分買った（＋）・売った（−）のと同じ向きかの目安。深い ITM（デルタ 0.80 以上の ITM）は、株と組み合わせた取引（配当の裁定・乗り換え）が多いので、向きの合計に入れずに別に示す。同じ満期・同じ種類で、買いと売りの枚数がほぼ同じ組は『組（スプレッド）の片側かも』と書く。
- 大口の『意味』: コール買い＝上げへの賭け、コール売り＝上値の重し（その価格を超えないとみる）、プット買い＝下げへの賭け・守り、プット売り＝下値の防御線（その価格を割らないとみる）。逆レバ ETF（SOXS・SQQQ）は、その ETF の上げ＝原指数の下げ。
- 建玉の増減: 建玉は1日1回（前の営業日の引け時点）しか更新されない。場中に実行すると、前の営業日に積まれた分が出る。
- 道筋（v6.6、opt_path.py）: 今の株価から上・下へ、ゼロガンマ・建玉の壁（上位3本）・次の壁（最大の壁の先で、最大の壁の建玉の3割以上ある行使価格）・ガンマ最大の行使価格・ガンマの山（株価より上で合計が最大）・平らになる価格（ガンマの合計の傾きが、最も急な所の4分の1以下になる所。これより上は、上げてもディーラーのガンマがほとんど増えず、ニュートラルに近い）・ガンマの谷（株価より下で最も深い）を価格の順に並べる。次の壁を探す範囲は株価の ±30〜60%（45日の 2σ）。1% 以内の関門はまとめる。
- ゼロガンマの推定の幅: IV を 0.85倍・1.15倍にしたときのゼロガンマの範囲（最小でも ±1%）。今の株価がその中なら『境目』。ゼロガンマは IV の取り方や満期の範囲で数% ずれる（他のサイトの図と違うことがある）ので、境目の中ではプラス・マイナスを決めつけない。
- 満期の内訳: 壁の建玉（45日以内の満期）のうち、次の満期（満期まで1日以上の最も近い満期）で消える割合。6割以上は『消える玉』、3〜6割は『半分ほど消える』、3割未満は『残る玉』。満期の後は、その壁が薄くなる（壁の支え・重しが弱まる）。主な満期は、次の満期を除いて、ガンマが最大の契約の満期。
- 壁の動き: 建玉の増減（前回の記録から）と、直近の取引日の大口（買い・売りの推定）を、同じ行使価格で並べる。コール売り＋建玉の増加＝上の壁の建設・増強、プット売り＋建玉の増加＝下の防御線の建設・増強、コール買い＝上げの的、プット買い＝下げの的・守り。その日の取引が建玉に出るのは次の営業日。誰の取引かは分からない。
- 2つの筋書き: 壁の配置とガンマ・想定の幅からの読みで、確率ではない。ガンマは値動きの大きさの目安で、向きは分からない。
- 価格の換算: レバ ETF の壁を原指数の動きに直して、原指数・他のレバ ETF の価格に換算する。日々の倍率の調整による目減りを入れる（log(レバの価格の比) ＝ 倍率 × log(1 + 原指数の動き) − (倍率² − 倍率)/2 × σ² × 年数。σ はレバの IV30 ÷ |倍率|、年数はその壁の主な満期まで）。例: 3倍のレバ ETF の IV が 200% ほどのとき、5週間で +56% になるには、原指数は単純な3分の1（+19%）より大きい約 +22% の上げが要る。SOXL・SOXS の原指数は SOXX と同じ半導体の指数。SMH は別の指数だが、動きは近いので 1倍とみる。
- 板は米国の取引時間外（日本時間の昼〜夕方）に崩れることがある。日本時間 23:30〜翌12時ごろの実行が確実。
- 参考の情報で、ベンザイテンシステムの判定には使っていません。

私は投資助言者ではありません。数値は今の板と過去データから計算した目安で、将来を保証しません。
