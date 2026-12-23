# 英语儿童卡通动物故事 · 第三季 12 集角色对白逐字稿与分镜脚本

**Animal Antics S3 · 听错啦！Oops, Misheard!（最小对立对误会季）**

- 依据技能：`kids-english-cartoon`（原创虚构动物童话，不涉及史实核查）
- **玩法**：每集一组英语易混词（如 `sheep / sleep`、`cake / lake`），三只动物你一句我一句，其中一只听岔了→引发小混乱→结尾反转（听错的版本居然也成真/化解）
- **台词形式**：全部角色对白（无旁白）；方括号 `[...]` 是动作 / 音效提示，**不配音**；配音只读「英文对白稿」
- 规格：15–20 秒 / 每集 5 镜 / 每集 1 个复现句型 / 每句 ≤7 词 / 每集 3 个动物角色
- 校验：`scripts/count_words.py --dialogue`（忽略 `Cat:` 角色名与 `[...]` 提示，2.25 词/秒 + 句间停 0.15s），12 集全部 `in_range=true`、无超长句
- **画风假设**：分镜提示词暂按 `flat-vector`（扁平矢量卡通）写；换画风整体替换「风格尾巴」（附录 B）
- **提示词组装公式**：`角色块 + 本镜提示词 + 风格尾巴`
- **教学点**：每集只对比一组音近词；配音时把两个词读音读清（可略夸张），字幕可给关键词加色（可选）
- **使用边界**：中文对照只作家长参考，不配音、不上屏

---

## A1 · Sheep or Sleep?（数羊变数睡）

**单元 A 农场与湖边** ｜ **易混词** `sheep / sleep` ｜ **实测** 19.9s · 39 词 · 17 句 · 最长 4 词 ｜ **句型** `One sheep, two sheep...`
**关键词** sheep 绵羊 · sleep 睡觉 · count 数　**音效** 打哈欠、羊咩、喔喔喔、呼噜

### 英文对白稿（配音只用这一块）

```
[0–4s]
Sheep: Count the sheep!
Dog: Count the... sleep? [yawn]

[4–8s]
Sheep: No! Sheep! Sheep!
Dog: One sheep, two sheep...

[8–12s]
Dog: Three sheep... [yawn] So sleepy.
Sheep: Me too.

[12–16s]
Dog: One sleep, two sleeps...
[Sheep lies down next to Dog]

[16–20s]
Rooster: Wake up! Cock-a-doodle-doo!
Dog: Shhh... one sheep, two sheep...
Rooster: One sheep, two sheep... [yawns] Zzz!
```

### 中文对照（仅家长参考）

```
[0–4s]
绵羊：数数绵羊吧！
小狗：数……睡觉？[打哈欠]

[4–8s]
绵羊：不对！绵羊！绵羊！
小狗：一只绵羊，两只绵羊……

[8–12s]
小狗：三只绵羊……[打哈欠] 好困啊。
绵羊：我也是。

[12–16s]
小狗：一只睡觉，两只睡觉……
[绵羊在小狗旁边趴下]

[16–20s]
公鸡：起床啦！喔喔喔！
小狗：嘘……一只绵羊，两只绵羊……
公鸡：一只绵羊，两只绵羊……[打哈欠] 呼……
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| One sheep, two sheep... | sheep / stars / cookies | 伸出手指一只两只地数 → 打哈欠、双手枕脸睡 |

**角色块**（每镜复制）：`small sleepy puppy with floppy brown ears and a blue collar; fluffy white sheep with curly wool and a pink nose; colorful rooster with red comb and orange beak`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 草地：绵羊指着自己让小狗数；小狗张大嘴打哈欠，眼皮耷拉 | wide / 困倦 | Sheep: Count the sheep! | sunny meadow, Sheep pointing at herself, sleepy puppy yawning with droopy eyes, wide shot |
| S2 | 4–8s | 绵羊着急地跺蹄重复；小狗坐在草地上掰着爪子认真数绵羊 | medium / 认真又迷糊 | Sheep: No! Sheep! Sheep! | Sheep stomping a hoof and pointing at herself, puppy sitting on the grass counting on his paws, medium shot |
| S3 | 8–12s | 特写：小狗数到第三只开始一点一点点头；绵羊在旁边也打起大哈欠 | close-up / 犯困 | Dog: Three sheep... | close-up, sleepy puppy nodding off mid-count, Sheep beside him yawning widely, warm afternoon light |
| S4 | 12–16s | 小狗躺倒在草地上睡着；绵羊挨着他趴下，眼皮慢慢合上 | medium / 安睡 | Dog: One sleep, two sleeps... | sleepy puppy lying down on the grass, Sheep snuggling down next to him, both with closed eyes, soft afternoon, medium shot |
| S5 | 16–20s | 篱笆上公鸡打鸣叫早；小狗眯着一只眼做“嘘”的手势；公鸡也打哈欠趴下 | wide / 搞笑收尾 | Rooster: Wake up! Cock-a-doodle-doo! | cheerful rooster on a fence crowing loudly, sleepy puppy shushing him with one eye open, rooster starting to yawn, sunny meadow, wide shot, tiny red ladybug on a fence post in the bottom-right corner |

---

## A2 · Cake or Lake?（蛋糕还是湖）

**单元 A 农场与湖边** ｜ **易混词** `cake / lake` ｜ **实测** 17.5s · 35 词 · 13 句 · 最长 4 词 ｜ **句型** `Cake by the lake!`
**关键词** cake 蛋糕 · lake 湖 · picnic 野餐　**音效** 水花、青蛙呱、铺野餐垫

### 英文对白稿（配音只用这一块）

```
[0–4s]
Rabbit: I made a cake!
Duck: A lake? I love lakes!

[4–7s]
Rabbit: No, a CAKE! [holds up cake]
Duck: A LAKE! [splashes in]

[7–11s]
Rabbit: Hmm... cake by the lake!
Frog: Cake by the lake? Yay!

[11–14s]
[Rabbit sets a picnic by the lake]
Duck: Cake by the lake! Yum!

[14–18s]
Rabbit: Best picnic ever!
Duck: More cake, please!
```

### 中文对照（仅家长参考）

```
[0–4s]
兔子：我做了一个蛋糕！
鸭子：一个湖？我爱湖！

[4–7s]
兔子：不对，是蛋糕！[举起蛋糕]
鸭子：是湖！[扑通跳进水里]

[7–11s]
兔子：嗯……那就湖边吃蛋糕！
青蛙：湖边蛋糕？好耶！

[11–14s]
[兔子在湖边铺好野餐]
鸭子：湖边吃蛋糕！好吃！

[14–18s]
兔子：最棒的野餐！
鸭子：再来一块！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Cake by the lake! | lake / beach / park | 双手比蛋糕 → 双手做波浪“湖” → 拍手说 yay |

**角色块**（每镜复制）：`small white rabbit with long pink-lined ears; small yellow duckling with orange beak; small bright green frog with big round eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 草地池塘边：兔子端出蛋糕得意展示；鸭子从水面探出头，听岔了 | wide / 兴奋 | Rabbit: I made a cake! | grassy meadow near a pond, Rabbit proudly holding up a cake, Duckling poking her head out of the water, wide shot |
| S2 | 4–7s | 兔子把蛋糕举高纠正；鸭子一头扎进湖里，大水花 | medium / 无奈又好笑 | Rabbit: No, a CAKE! | Rabbit holding the cake high, Duckling diving into the pond with a splash, water drops flying, medium shot |
| S3 | 7–11s | 兔子看看蛋糕又看看湖，想到主意笑了；青蛙从荷叶上探头拍手 | medium / 灵机一动 | Rabbit: Hmm... cake by the lake! | Rabbit looking at the cake then the lake, a bright smile, Frog popping up on a lily pad clapping, medium shot |
| S4 | 11–14s | 湖边铺好野餐垫，蛋糕摆中间，兔子、鸭子、青蛙围坐 | wide / 温馨 | Duck: Cake by the lake! Yum! | picnic blanket by the lake, cake in the middle, Rabbit and Duckling and Frog sitting around happily, medium wide shot |
| S5 | 14–18s | 鸭子嘴边沾着奶油还要；青蛙腮帮鼓鼓；兔子笑着举蛋糕 | wide / 满足 | Rabbit: Best picnic ever! | Duckling with cream on her beak asking for more, Frog with puffed cheeks, Rabbit grinning beside the cake, sunny lake, wide shot, tiny red ladybug on a lily pad in the bottom-right corner |

---

## A3 · Goat or Boat?（山羊还是小船）

**单元 A 农场与湖边** ｜ **易混词** `goat / boat` ｜ **实测** 19.7s · 39 词 · 16 句 · 最长 4 词 ｜ **句型** `Goat on a boat!`
**关键词** goat 山羊 · boat 小船 · row 划　**音效** 水花、羊咩、划水哗啦、猪笑

### 英文对白稿（配音只用这一块）

```
[0–4s]
Duck: Help! A boat!
Goat: A boat? I'm a goat!

[4–8s]
Duck: A boat! A boat!
Goat: A goat! A goat! [hops in]

[8–12s]
[Goat climbs onto the little boat]
Goat: Goat on a boat!
Duck: Goat on a boat?

[12–16s]
Goat: Row, row, row! [paddles with his horns]
Duck: Wow! Good goat!

[16–20s]
Pig: [from shore] Goat on a boat! Ha-ha!
Duck: Best boat ever!
```

### 中文对照（仅家长参考）

```
[0–4s]
鸭子：救命！我要一条船！
山羊：船？我是一只山羊！

[4–8s]
鸭子：船！船！
山羊：山羊！山羊！[跳进来]

[8–12s]
[山羊跳上小船]
山羊：山羊上船啦！
鸭子：山羊上船？

[12–16s]
山羊：划呀划！[用角划水]
鸭子：哇！好样的山羊！

[16–20s]
小猪：[岸上] 山羊上船啦！哈哈！
鸭子：最棒的船！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Goat on a boat! | goat / duck / pig; boat / bus / bike | 双手做划桨动作 + 学山羊“咩” |

**角色块**（每镜复制）：`small yellow duckling with orange beak; white mountain goat with small horns and a little beard; pink piglet with curly tail`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 河边：鸭子站在小木船上着急招手；山羊在岸上歪头不明白 | wide / 着急又懵 | Duck: Help! A boat! | riverside, Duckling standing on a small wooden boat waving for help, Goat on the bank tilting his head, wide shot |
| S2 | 4–8s | 鸭子跺脚指着船喊 boat；山羊蹦进水边浅滩溅起水花 | medium / 各说各的 | Duck: A boat! A boat! | Duckling stomping and pointing at the boat, Goat hopping into the shallow water with a splash, medium shot |
| S3 | 8–12s | 山羊四蹄稳稳站到小船上，自豪挺胸；鸭子仰头看呆 | medium / 惊讶 | Goat: Goat on a boat! | Goat standing proudly on the little wooden boat, Duckling looking up at him surprised, boat wobbling gently, medium shot |
| S4 | 12–16s | 山羊低头用两只角当桨左右划水，小船前进；鸭子拍翅膀 | medium / 给力 | Goat: Row, row, row! | Goat lowering his horns to paddle the water like oars, the little boat moving forward, Duckling flapping her wings happily, medium shot |
| S5 | 16–20s | 岸上小猪大笑挥手；船上鸭子和山羊开心航行 | wide / 欢乐 | Pig: [from shore] Goat on a boat! | Piglet on the shore laughing and waving, Goat and Duckling sailing happily on the little boat, wide shot, tiny red ladybug on a lily pad in the bottom-right corner |

---

## B1 · Cat or Hat?（猫还是帽子）

**单元 B 森林与花园** ｜ **易混词** `cat / hat` ｜ **实测** 18.8s · 38 词 · 13 句 · 最长 5 词 ｜ **句型** `A cat on a hat!`
**关键词** cat 猫 · hat 帽子 · heavy 重的　**音效** 弹跳、布料压皱、猫叫、笑声

### 英文对白稿（配音只用这一块）

```
[0–4s]
Rabbit: Look at my hat!
Cat: A cat? Where?

[4–8s]
Rabbit: No, a HAT! [points to flower hat]
Cat: Nice hat!

[8–11s]
[Cat jumps onto Rabbit's hat]
Cat: A cat on a hat!
Rabbit: So heavy!

[11–15s]
Pig: Ha-ha! A cat on a hat!
Cat: A hat for a cat!

[15–19s]
Rabbit: Best hat ever!
Pig: Meow... I mean, wow!
```

### 中文对照（仅家长参考）

```
[0–4s]
兔子：看看我的帽子！
猫：一只猫？在哪儿？

[4–8s]
兔子：不是，是帽子！[指花朵帽]
猫：好漂亮的帽子！

[8–11s]
[猫跳到兔子帽子上]
猫：猫在帽子上！
兔子：好重！

[11–15s]
小猪：哈哈！猫在帽子上！
猫：猫的帽子！

[15–19s]
兔子：最棒的帽子！
小猪：喵……我是说，哇！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| A cat on a hat! | cat / pig / frog; hat / bed / box | 双手在头顶比帽子 → 轻轻一按说 heavy |

**角色块**（每镜复制）：`small white rabbit with long pink-lined ears; orange tabby cat with striped tail; pink piglet with curly tail`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 花园里：兔子戴着大花朵帽转圈；猫左右张望到处找猫 | medium / 疑惑 | Rabbit: Look at my hat! | garden, Rabbit wearing a big flowered sunhat twirling, Cat looking around confused for another cat, medium shot |
| S2 | 4–8s | 兔子指着头顶帽子；猫凑近看，眼睛一亮 | medium / 恍然 | Rabbit: No, a HAT! | Rabbit pointing at her flower hat, Cat leaning in with wide eyes, garden flowers, medium shot |
| S3 | 8–11s | 猫一下跳上帽子趴好，帽子被压歪；兔子瞪大眼 | medium / 搞笑 | Cat: A cat on a hat! | Cat jumping onto the top of Rabbit's hat and curling up, hat squashing down, Rabbit wide-eyed with surprise, medium shot |
| S4 | 11–15s | 小猪捂嘴大笑；猫在帽子上得意眯眼；兔耳朵被压得耷拉 | medium / 爆笑 | Pig: Ha-ha! A cat on a hat! | Piglet covering his mouth laughing, Cat sitting smugly on the squashed hat, Rabbit's ears drooping under the weight, medium shot |
| S5 | 15–19s | 兔子顶着帽子上的猫笑着往前走；小猪在后面偷笑 | wide / 温馨 | Rabbit: Best hat ever! | Rabbit happily carrying the Cat on her hat, Piglet giggling behind, sunny garden, wide shot, tiny red ladybug on a flower in the bottom-right corner |

---

## B2 · Bear or Pear?（熊还是梨）

**单元 B 森林与花园** ｜ **易混词** `bear / pear` ｜ **实测** 19.1s · 37 词 · 18 句 · 最长 5 词 ｜ **句型** `A pear from a bear!`
**关键词** bear 熊 · pear 梨 · share 分享　**音效** 紧张鼓点、咬梨脆响、熊的低音

### 英文对白稿（配音只用这一块）

```
[0–4s]
Mouse: Watch out! A BEAR!
Squirrel: A PEAR? Yum, yum!

[4–8s]
Mouse: No, no! BEAR! Run!
Squirrel: PEAR! Where?

[8–11s]
[Bear walks out holding pears]
Bear: Looking for pears?
Squirrel: A bear... with pears!

[11–15s]
Mouse: Run, Squirrel!
Bear: Wait! Pear from a bear!

[15–19s]
Squirrel: A pear from a bear!
Mouse: Thank you, Bear! Yum!
```

### 中文对照（仅家长参考）

```
[0–4s]
小鼠：小心！有一只熊！
松鼠：一个梨？好吃好吃！

[4–8s]
小鼠：不，不是！是熊！快跑！
松鼠：梨！在哪儿？

[8–11s]
[熊抱着一堆梨走出来]
熊：在找梨吗？
松鼠：一只熊……抱着梨！

[11–15s]
小鼠：快跑，松鼠！
熊：等等！熊的梨！

[15–19s]
松鼠：熊给的梨！
小鼠：谢谢你，熊！好吃！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| A pear from a bear! | pear / apple / banana; bear / dog / frog | 双手比大圆当“熊” → 双手比小梨 → 递给对方 |

**角色块**（每镜复制）：`small grey mouse with big round ears; small orange squirrel with big fluffy tail; big gentle brown bear with a honey-colored muzzle`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 林间小路：小鼠惊慌指着前方；松鼠却歪头闻空气，一脸馋 | medium / 紧张又馋 | Mouse: Watch out! A BEAR! | forest path, Mouse pointing ahead in alarm, Squirrel tilting her head sniffing the air dreamily, medium shot |
| S2 | 4–8s | 小鼠拽松鼠胳膊要跑；松鼠蹲下四处找梨 | medium / 各急各的 | Mouse: No, no! BEAR! Run! | Mouse tugging Squirrel's arm to run, Squirrel crouching and looking around for pears, medium shot |
| S3 | 8–11s | 大熊抱着一筐黄梨慢慢走出来；松鼠抬头看呆 | medium / 意外 | Bear: Looking for pears? | big gentle Bear walking out holding a basket full of yellow pears, Squirrel looking up amazed, forest path, medium shot |
| S4 | 11–15s | 小鼠躲到松鼠身后；熊温柔递出一个梨 | medium / 温和 | Bear: Wait! Pear from a bear! | Mouse hiding behind Squirrel, Bear offering a yellow pear with a warm smile, medium shot |
| S5 | 15–19s | 松鼠和小鼠捧着梨啃得开心；熊也拿着一个在吃 | wide / 甜甜的 | Squirrel: A pear from a bear! | Squirrel and Mouse munching pears happily, Bear munching one too, forest clearing, wide shot, tiny red ladybug on a branch in the bottom-right corner |

---

## B3 · Fox or Box?（狐狸还是盒子）

**单元 B 森林与花园** ｜ **易混词** `fox / box` ｜ **实测** 19.1s · 38 词 · 15 句 · 最长 5 词 ｜ **句型** `A fox in a box!`
**关键词** fox 狐狸 · box 盒子 · surprise 惊喜　**音效** 掀盒盖、彩纸飘、弹簧“啵”、笑声

### 英文对白稿（配音只用这一块）

```
[0–4s]
Hen: Look! A big box!
Duck: A big FOX? Run!

[4–8s]
Hen: No, a BOX! [opens the lid]
Duck: Oh? A box!

[8–11s]
[Fox pops out]
Fox: Hello, Duck!
Duck: A fox in a box!

[11–15s]
Hen: Ha-ha! Surprise!
Fox: Welcome to my party!

[15–19s]
Duck: A fox in a box! Ha-ha!
Fox: Cake inside too!
```

### 中文对照（仅家长参考）

```
[0–4s]
母鸡：看！一个大盒子！
鸭子：一只大狐狸？快跑！

[4–8s]
母鸡：不是，是盒子！[打开盖子]
鸭子：咦？盒子！

[8–11s]
[狐狸从盒子里蹦出来]
狐狸：你好，鸭子！
鸭子：盒子里的狐狸！

[11–15s]
母鸡：哈哈！惊喜！
狐狸：欢迎来我的派对！

[15–19s]
鸭子：盒子里的狐狸！哈哈！
狐狸：里面还有蛋糕！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| A fox in a box! | fox / cat / frog; box / bag / hat | 双手比大盒子 → 突然“啵”地从盒里蹦出来 |

**角色块**（每镜复制）：`white hen with red comb; small yellow duckling with orange beak; orange fox with white chest tip and big bushy tail`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 农场院子：地上一个系彩带的大礼物盒；母鸡指着盒子；鸭子吓得后退 | wide / 警惕 | Hen: Look! A big box! | farmyard, a big gift box with a ribbon, Hen pointing at it, Duckling backing away nervously, wide shot |
| S2 | 4–8s | 母鸡掀开盒盖，彩色丝带飘出来；鸭子凑近探头看 | medium / 好奇 | Hen: No, a BOX! | Hen lifting the lid of the big box, colorful ribbons popping out, Duckling leaning in curiously, medium shot |
| S3 | 8–11s | 狐狸从盒子里蹦出来挥手，彩纸飞起；鸭子吓得羽毛炸开 | medium / 惊喜 | Fox: Hello, Duck! | Fox popping out of the big box with a friendly wave, confetti flying, Duckling startled with feathers puffed, medium shot |
| S4 | 11–15s | 母鸡张开翅膀笑；狐狸做“欢迎”手势；院子挂起小彩旗和气球 | medium / 祝贺 | Hen: Ha-ha! Surprise! | Hen laughing with wings out, Fox gesturing welcome, small party bunting and balloons in the farmyard, medium shot |
| S5 | 15–19s | 鸭子、母鸡、狐狸围着盒子吃蛋糕；派对气氛 | wide / 开心 | Duck: A fox in a box! Ha-ha! | Duckling, Hen and Fox gathered around the box with cake, party mood, farmyard, wide shot, tiny red ladybug on the corner of the box in the bottom-right corner |

---

## C1 · Tree or Three?（树还是三）

**单元 C 动物园的乌龙** ｜ **易混词** `tree / three` ｜ **实测** 18.2s · 36 词 · 15 句 · 最长 4 词 ｜ **句型** `Three in a tree!`
**关键词** tree 树 · three 三 · monkey 猴子　**音效** 树叶沙沙、猴子吱吱、数数声

### 英文对白稿（配音只用这一块）

```
[0–4s]
Owl: Look at that tree!
Elephant: A tree? I see THREE!

[4–7s]
Owl: No, ONE tree!
Elephant: Oh! One TREE!

[7–11s]
Monkey: One tree? Hmm...
[Two more monkeys pop out]
Monkey: No... THREE!

[11–14s]
Owl: Three monkeys?
Elephant: Three in a tree!

[14–18s]
Monkeys: Three in a tree! Ha-ha!
Owl: One tree, three monkeys!
```

### 中文对照（仅家长参考）

```
[0–4s]
猫头鹰：看那棵树！
大象：一棵树？我看到三！

[4–7s]
猫头鹰：不，一棵树！
大象：哦！一棵树！

[7–11s]
猴子：一棵树？嗯……
[另两只猴子探出头]
猴子：不对……三只！

[11–14s]
猫头鹰：三只猴子？
大象：树上有三只！

[14–18s]
猴子们：树上有三只！哈哈！
猫头鹰：一棵树，三只猴！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Three in a tree! | three / two; tree / car / box | 手指比 3 → 双臂上举当大树 |

**角色块**（每镜复制）：`round brown-and-cream owl with big yellow eyes; small grey elephant with big ears and short trunk; three small brown monkeys with tan faces and curly tails`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 大树：猫头鹰蹲在枝上指着树干；大象仰头看；叶丛后隐约露一条猴尾巴 | wide / 欣赏 | Owl: Look at that tree! | a tall leafy tree, Owl perched on a branch pointing at the trunk, Elephant looking up, a monkey tail peeking from behind the leaves, wide shot |
| S2 | 4–7s | 猫头鹰竖起一根羽毛比“一”；大象挠头 | medium / 认真 | Owl: No, ONE tree! | Owl holding up one wing feather, Elephant scratching his head with his trunk, medium shot |
| S3 | 7–11s | 三只猴子从叶子里依次探出排成一排，第一只指着自己 | medium / 调皮 | Monkey: One tree? Hmm... | three monkeys popping out from the leaves in a row, the first one pointing at himself, medium shot |
| S4 | 11–14s | 猫头鹰瞪圆眼数数；大象竖起鼻子比“三” | medium / 惊喜 | Owl: Three monkeys? | Owl with wide eyes counting, Elephant raising his trunk counting three, medium shot |
| S5 | 14–18s | 三只猴子倒挂在树上笑；猫头鹰和大象在树下笑 | wide / 欢乐 | Monkeys: Three in a tree! Ha-ha! | three monkeys hanging upside down from the tree giggling, Owl and Elephant laughing below, wide shot, tiny red ladybug on a branch in the bottom-right corner |

---

## C2 · Duck or Truck?（鸭子还是卡车）

**单元 C 动物园的乌龙** ｜ **易混词** `duck / truck` ｜ **实测** 19.6s · 39 词 · 15 句 · 最长 5 词 ｜ **句型** `A duck in a truck!`
**关键词** duck 鸭子 · truck 卡车 · ride 兜风　**音效** 引擎呜呜、喇叭嘀嘀、嘎嘎

### 英文对白稿（配音只用这一块）

```
[0–4s]
Pig: Look! A big truck!
Duck: A big DUCK? Me?

[4–8s]
Pig: A TRUCK! Vroom, vroom!
Duck: A DUCK! Quack, quack!

[8–12s]
[Duck drives up in a truck]
Duck: Beep, beep! Hop in!

[12–16s]
Pig: A duck in a truck!
Frog: A duck in a truck! Vroom!

[16–20s]
Duck: A duck drives a truck!
Pig: Best ride ever!
```

### 中文对照（仅家长参考）

```
[0–4s]
小猪：看！一辆大卡车！
鸭子：一只大鸭子？我？

[4–8s]
小猪：是卡车！呜呜！
鸭子：是鸭子！嘎嘎！

[8–12s]
[鸭子开着卡车驶来]
鸭子：嘀嘀！上车！

[12–16s]
小猪：鸭子开卡车！
青蛙：鸭子开卡车！呜呜！

[16–20s]
鸭子：鸭子开卡车！
小猪：最棒的兜风！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| A duck in a truck! | duck / frog / pig; truck / bus / boat | 手握方向盘 → 按喇叭 beep beep |

**角色块**（每镜复制）：`pink piglet with curly tail; small yellow duckling with orange beak; small bright green frog with big round eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 乡间土路：小猪兴奋指向远处扬起的尘土；鸭子指着自己鼻子一脸疑惑 | medium / 误会 | Pig: Look! A big truck! | country road, Piglet pointing excitedly at dust in the distance, Duckling pointing at her own beak confused, medium shot |
| S2 | 4–8s | 小猪用蹄子比划方向盘；鸭子挺胸学鸭子叫 | medium / 各说各的 | Pig: A TRUCK! Vroom, vroom! | Piglet imitating a steering wheel with his hooves, Duckling puffing her chest quacking proudly, medium shot |
| S3 | 8–12s | 一辆红色小卡车开来，鸭子坐在驾驶座按喇叭；小猪瞪大眼 | medium wide / 惊喜 | Duck: Beep, beep! Hop in! | a small red truck driving up, Duckling in the driver's seat beeping the horn, Piglet wide-eyed, medium wide shot |
| S4 | 12–16s | 小猪蹦上副驾，青蛙跳进车斗，卡车出发扬起尘土 | medium wide / 兴奋 | Pig: A duck in a truck! | Piglet hopping into the passenger seat, Frog jumping into the truck bed, Duckling driving, dust trail, medium wide shot |
| S5 | 16–20s | 小卡车沿路开远，鸭子在开车，小猪和青蛙欢呼 | wide / 兜风 | Duck: A duck drives a truck! | the small truck rolling down the road with Duckling driving, Piglet and Frog cheering, sunny countryside, wide shot, tiny red ladybug on a leaf by the road in the bottom-right corner |

---

## C3 · Fish or Dish?（鱼还是盘子）

**单元 C 动物园的乌龙** ｜ **易混词** `fish / dish` ｜ **实测** 18.7s · 37 词 · 15 句 · 最长 5 词 ｜ **句型** `Fish on a dish!`
**关键词** fish 鱼 · dish 盘子 · friend 朋友　**音效** 盘子叮当、水花、鱼尾拍打

### 英文对白稿（配音只用这一块）

```
[0–4s]
Cat: Time for fish!
Dog: A dish? Okay!

[4–8s]
Dog: Here's a dish!
Cat: No, no! Fish!

[8–11s]
[Fish jumps onto the dish]
Fish: Fish on a dish!
Cat: Oh! A fish!

[11–15s]
Dog: A fish on a dish?
Fish: Just visiting!

[15–19s]
Fish: Fish on a dish! But no eating!
Cat: Okay, friend!
Dog: Fish friend!
```

### 中文对照（仅家长参考）

```
[0–4s]
猫：吃鱼时间到！
狗：一个盘子？好呀！

[4–8s]
狗：盘子来啦！
猫：不对不对！是鱼！

[8–11s]
[鱼跳到盘子上]
鱼：盘子上有鱼！
猫：哦！一条鱼！

[11–15s]
狗：盘子上的鱼？
鱼：只是来串门！

[15–19s]
鱼：盘子上有鱼！但不许吃！
猫：好吧，朋友！
狗：鱼朋友！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Fish on a dish! | fish / cake / pear (on a dish) | 双手摊平当盘子 → 一只手在盘上做小鱼游 |

**角色块**（每镜复制）：`orange tabby cat with striped tail; shaggy brown dog with floppy ears; chubby blue-grey fish with big eyes and shiny scales`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 动物厨房餐桌：猫舔着嘴等吃鱼；狗竖起耳朵听岔；窗外能看见小池塘 | medium / 馋 | Cat: Time for fish! | animal kitchen table, Cat licking her lips hungrily, Dog perking his ears, a small pond visible outside the window, medium shot |
| S2 | 4–8s | 狗得意地端来一个空盘子；猫扶额，指着窗外的池塘 | medium / 无奈 | Dog: Here's a dish! | Dog proudly carrying an empty dish, Cat facepawing and pointing toward the pond outside, medium shot |
| S3 | 8–11s | 一条鱼从池塘方向跃起落进盘子，摆了个造型；猫惊喜 | medium / 惊喜 | Fish: Fish on a dish! | Fish leaping up and landing neatly on the dish with a splash, striking a pose, Cat delighted, medium shot |
| S4 | 11–15s | 狗凑近歪头盯着盘子里的鱼；鱼眨眼挥鱼鳍 | medium / 疑惑又俏皮 | Dog: A fish on a dish? | Dog leaning in tilting his head at the fish on the dish, Fish waving a fin, medium shot |
| S5 | 15–19s | 鱼立在盘子上摇尾巴；猫和狗围着桌子笑 | wide / 搞笑温馨 | Fish: Fish on a dish! But no eating! | Fish standing on the dish waving its tail, Cat and Dog laughing around the table, cozy kitchen, wide shot, tiny red ladybug on the windowsill in the bottom-right corner |

---

## D1 · Bug or Mug?（小虫还是杯子）

**单元 D 吓一跳的误会** ｜ **易混词** `bug / mug` ｜ **实测** 19.6s · 38 词 · 18 句 · 最长 5 词 ｜ **句型** `A bug in a mug!`
**关键词** bug 小虫 · mug 杯子 · milk 牛奶　**音效** 倒牛奶、小虫嗡嗡、猫惊叫、青蛙笑

### 英文对白稿（配音只用这一块）

```
[0–4s]
Frog: Look! A bug!
Cat: A mug? For me?

[4–8s]
Frog: No! A bug! Cute!
Cat: A bug?

[8–12s]
[Cat brings a mug of milk]
Cat: Here, milk!
Frog: Look! A bug in a mug!

[12–16s]
Cat: A bug? In my mug?
Bug: Hi!
Cat: Eek!

[16–20s]
Frog: A bug in a mug! Ha-ha!
Cat: New mug, please!
```

### 中文对照（仅家长参考）

```
[0–4s]
青蛙：看！一只小虫！
猫：一个杯子？给我的？

[4–8s]
青蛙：不对！是小虫！好可爱！
猫：小虫？

[8–12s]
[猫端来一杯牛奶]
猫：来，牛奶！
青蛙：猫，快看！杯子里有小虫！

[12–16s]
猫：小虫？在我的杯子里？
小虫：嗨！
猫：呀！

[16–20s]
青蛙：杯子里的小虫！哈哈！
猫：我要换个新杯子！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| A bug in a mug! | bug / bee / snail; mug / cup / jug | 双手握杯 → 指杯口瞪大眼说 Eek! |

**角色块**（每镜复制）：`small bright green frog with big round eyes; orange tabby cat with striped tail; tiny red-and-black ladybug with big eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 池塘边：青蛙指着叶子上的一只小瓢虫；猫眼睛一亮想到牛奶 | medium / 馋 | Frog: Look! A bug! | pond side, Frog pointing at a tiny ladybug on a leaf, Cat brightening up thinking of milk, medium shot |
| S2 | 4–8s | 青蛙捧着小虫给猫看；猫凑近眯眼打量 | medium / 好奇 | Frog: No! A bug! Cute! | Frog holding the tiny ladybug on a leaf, Cat leaning in squinting at it, medium shot |
| S3 | 8–12s | 猫端来一杯牛奶；小虫已爬到杯口；青蛙张大嘴指着杯子 | medium / 惊恐搞笑 | Frog: Look! A bug in a mug! | Cat carrying a mug of milk, tiny ladybug climbing along the rim, Frog gasping and pointing at the mug, medium shot |
| S4 | 12–16s | 特写杯口：小虫挥触角打招呼；猫凑近后猛地吓退，毛炸起 | close-up / 吓到 | Cat: A bug? In my mug? | close-up of the mug rim, tiny ladybug waving hello, Cat leaning in then jumping back with fur puffed, close-up |
| S5 | 16–20s | 青蛙叉腰大笑；猫把杯子嫌弃地端得老远；小虫在桌上挥手 | wide / 好笑 | Frog: A bug in a mug! Ha-ha! | Frog laughing with hands on hips, Cat holding the mug far away with a disgusted face, ladybug waving from the table, cozy kitchen, wide shot, a second ladybug peeking from the windowsill in the bottom-right corner |

---

## D2 · Frog or Fog?（青蛙还是雾）

**单元 D 吓一跳的误会** ｜ **易混词** `frog / fog` ｜ **实测** 19.1s · 37 词 · 18 句 · 最长 5 词 ｜ **句型** `A frog in the fog!`
**关键词** frog 青蛙 · fog 雾 · see 看见　**音效** 雾气呼呼、蛙鸣、笑声

### 英文对白稿（配音只用这一块）

```
[0–4s]
Rabbit: Wow... so much fog!
Duck: A frog? Where?

[4–8s]
Rabbit: No, FOG! I can't see!
Duck: A FROG! Here?

[8–11s]
[Frog lands on Duck's head]
Frog: Ribbit!
Duck: A FROG!

[11–15s]
Rabbit: Oh! A frog in the fog!
Duck: Frog in the fog! Hi!

[15–19s]
Frog: Hello! Nice fog!
Rabbit: Ha-ha! Best fog ever!
```

### 中文对照（仅家长参考）

```
[0–4s]
兔子：哇……雾好大！
鸭子：一只青蛙？在哪儿？

[4–8s]
兔子：不是，是雾！我都看不见了！
鸭子：一只青蛙！这儿吗？

[8–11s]
[青蛙落在鸭子头上]
青蛙：呱！
鸭子：一只青蛙！

[11–15s]
兔子：哦！雾里的一只青蛙！
鸭子：雾里的青蛙！嗨！

[15–19s]
青蛙：你好！这雾真不错！
兔子：哈哈！最棒的雾！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| A frog in the fog! | frog / rabbit / duck; fog / rain / snow | 双手在眼前拨雾 → 突然指头顶说 a frog! |

**角色块**（每镜复制）：`small white rabbit with long pink-lined ears; small yellow duckling with orange beak; small bright green frog with big round eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 浓雾草地：白雾厚厚一层；兔子眯眼摸索前进；鸭子兴奋东张西望 | wide / 朦胧 | Rabbit: Wow... so much fog! | soft thick white fog over a meadow, Rabbit squinting and feeling her way, Duckling looking around excitedly, wide shot |
| S2 | 4–8s | 兔子挥爪拨雾；鸭子仰头在雾里找青蛙 | medium / 认真找 | Rabbit: No, FOG! I can't see! | Rabbit waving a paw through the fog, Duckling tipping her head back searching the mist, medium shot |
| S3 | 8–11s | 青蛙从雾中掉下来正好落在鸭子头顶；鸭子眼睛往上看 | medium / 惊喜 | Frog: Ribbit! | Frog dropping out of the fog and landing on Duckling's head, Duckling eyes crossing upward, medium shot |
| S4 | 11–15s | 雾散了些，兔子指着鸭子头上的青蛙笑；青蛙挥手 | medium wide / 开心 | Rabbit: Oh! A frog in the fog! | fog thinning, Rabbit pointing at Frog sitting on Duckling's head, Frog waving, medium wide shot |
| S5 | 15–19s | 三只并排笑，阳光从雾里透出来 | wide / 明亮 | Frog: Hello! Nice fog! | Rabbit, Duckling and Frog laughing together as sunlight breaks through, soft mist around, wide shot, tiny red ladybug on a grass blade in the bottom-right corner |

---

## D3 · Bee or Sea?（蜜蜂还是大海）

**单元 D 吓一跳的误会** ｜ **易混词** `bee / sea` ｜ **实测** 16.8s · 33 词 · 14 句 · 最长 4 词 ｜ **句型** `Bee at the sea!`
**关键词** bee 蜜蜂 · sea 大海 · blue 蓝　**音效** 蜜蜂嗡嗡、海浪、象鼻喷水

### 英文对白稿（配音只用这一块）

```
[0–3s]
Bird: Look! A bee!
Elephant: The sea? Yay!

[3–7s]
Bird: No, a BEE! On your hat!
Elephant: A bee? Oh, hi!

[7–10s]
[Elephant walks to the beach]
Elephant: The sea! So blue!

[10–14s]
Bee: Bee at the sea!
Bird: Bee at the sea!

[14–17s]
Bee: Best day ever!
Elephant: Splash, splash!
```

### 中文对照（仅家长参考）

```
[0–3s]
小鸟：看！一只蜜蜂！
大象：大海？好耶！

[3–7s]
小鸟：不是，是蜜蜂！在你帽子上！
大象：蜜蜂？哦，你好！

[7–10s]
[大象来到海边]
大象：大海！真蓝！

[10–14s]
蜜蜂：蜜蜂来海边啦！
小鸟：蜜蜂来海边啦！

[14–17s]
蜜蜂：最棒的一天！
大象：啪嗒，啪嗒！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Bee at the sea! | bee / crab / seal; sea / beach / pool | 手指上方画圈“嗡嗡” → 双手做海浪 |

**角色块**（每镜复制）：`small round blue bird with yellow beak; small chubby grey elephant with big ears and short trunk; tiny yellow-and-black bee with little wings`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 森林边：小鸟指着大象帽沿上的一只小蜜蜂；大象眯眼望向远方，以为在说大海 | medium / 兴奋 | Bird: Look! A bee! | forest edge, Bird pointing at a tiny bee on Elephant's hat, Elephant smiling toward the horizon, medium shot |
| S2 | 3–7s | 小鸟扇翅膀强调是蜜蜂；小蜜蜂从帽沿探出挥手；大象斗鸡眼往上看 | medium / 好奇 | Bird: No, a BEE! On your hat! | Bird flapping and pointing at the bee, tiny Bee waving from the brim of Elephant's hat, Elephant crossing his eyes to look up, medium shot |
| S3 | 7–10s | 沙滩与蓝色大海：大象踩上沙子；蜜蜂停在帽子上 | wide / 开阔 | Elephant: The sea! So blue! | sandy beach with blue sea and small waves, Elephant stepping onto the sand, Bee perched on his hat, wide shot |
| S4 | 10–14s | 大象把鼻子伸进海浪；蜜蜂在帽子上举翅欢呼；小鸟在旁飞 | medium / 快乐 | Bee: Bee at the sea! | Elephant dipping his trunk into the wave, Bee cheering with wings up on his hat, Bird flying beside, medium shot |
| S5 | 14–17s | 大象用鼻子朝海浪喷水；蜜蜂和小鸟大笑 | wide / 夏日 | Bee: Best day ever! | Elephant spraying water from his trunk over the waves, Bee and Bird laughing, sunny beach, wide shot, tiny red ladybug on the sand in the bottom-right corner |

---

## 附录 A · 12 集校验总表（`count_words.py --dialogue` 实测）

| 编号 | 英文标题 | 易混词对 | 词数 | 句数 | 预计秒 | 最长句 | 结果 |
|---|---|---|---|---|---|---|---|
| A1 | Sheep or Sleep? | sheep / sleep | 39 | 17 | 19.9 | 4 词 | ✅ 15–20s |
| A2 | Cake or Lake? | cake / lake | 35 | 13 | 17.5 | 4 词 | ✅ 15–20s |
| A3 | Goat or Boat? | goat / boat | 39 | 16 | 19.7 | 4 词 | ✅ 15–20s |
| B1 | Cat or Hat? | cat / hat | 38 | 13 | 18.8 | 5 词 | ✅ 15–20s |
| B2 | Bear or Pear? | bear / pear | 37 | 18 | 19.1 | 5 词 | ✅ 15–20s |
| B3 | Fox or Box? | fox / box | 38 | 15 | 19.1 | 5 词 | ✅ 15–20s |
| C1 | Tree or Three? | tree / three | 36 | 15 | 18.2 | 4 词 | ✅ 15–20s |
| C2 | Duck or Truck? | duck / truck | 39 | 15 | 19.6 | 5 词 | ✅ 15–20s |
| C3 | Fish or Dish? | fish / dish | 37 | 15 | 18.7 | 5 词 | ✅ 15–20s |
| D1 | Bug or Mug? | bug / mug | 38 | 18 | 19.6 | 5 词 | ✅ 15–20s |
| D2 | Frog or Fog? | frog / fog | 37 | 18 | 19.1 | 5 词 | ✅ 15–20s |
| D3 | Bee or Sea? | bee / sea | 33 | 14 | 16.8 | 4 词 | ✅ 15–20s |

> 全部满足：15–20s、无超 7 词句子；每集只有 1 个复现句型（出现 2 次）；每集 3 个动物角色以对白互动；结尾均有画面可见的反转。角色名与方括号 `[舞台提示]` 不计入词数。

## 附录 B · 三套画风尾巴（整体替换用）

- **flat-vector（本批默认）**
  `flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`
- **clay-3d**
  `cute 3D clay render, soft matte clay texture, rounded chubby shapes, warm studio lighting, shallow depth of field, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`
- **watercolor-picturebook**
  `soft watercolor children's picture book, gentle pastel palette, textured paper, loose charming strokes, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`

## 附录 C · 批量校验命令（对白稿）

```bash
python3 ~/.workbuddy/skills/kids-english-cartoon/scripts/count_words.py --dialogue --text "<对白稿>" --json
```

## 附录 D · 后续阶段（未做，按需开启）

- 配音：每集 3 个角色 → 建议 3 种不同音色；易混词对读清（如 sheep 的 sh / sleep 的 sl），舞台提示不念
- 配图：按上面 5 镜提示词逐镜生图（flat-vector 可直接用）；易混词对应的两组道具/角色要在画面里看得见
- 剪映草稿：复用 story-studio 的 `render-history-video`（1080×1920、30fps、默认不上字幕）
- 教学延伸：可把「易混词对」做成片尾 1 秒单词卡（sheep / sleep），或单独发图文
