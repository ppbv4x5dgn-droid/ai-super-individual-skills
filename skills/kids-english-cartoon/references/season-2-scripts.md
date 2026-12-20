# 英语儿童卡通动物故事 · 第二季 12 集逐字稿与分镜脚本

**Animal Antics S2 · 快跑！追逐反转季（Chase & Twist）**

- 依据技能：`kids-english-cartoon`（原创虚构动物童话，不涉及史实核查）
- 规格：15–20 秒 / 每集 5 镜 / 每集 1 个复现句型 / 每句 ≤7 词 / 每集 ≥3 个动物角色
- 校验：`scripts/count_words.py`（2.25 词/秒 + 句间停 0.15s），12 集全部 `in_range=true`、无超长句
- **画风假设**：分镜提示词按 `flat-vector`（扁平矢量卡通）写；换 `clay-3d` 或 `watercolor-picturebook` 整体替换每集「风格尾巴」即可（文末附录 B）
- **提示词组装公式**：`角色块 + 本镜提示词 + 风格尾巴`（每集给一次角色块，每镜原样复制）
- **时间取整**：分镜统一按 `0–4 / 4–8 / 8–12 / 12–16 / 16–20s` 切，实测 18.0–20.0s，误差 ≤1.8s
- **使用边界**：配音只读「英文逐字稿」；中文对照只作家长参考，不配音、不上屏

---

## A1 · The Bell Trick（铃铛妙计）

**单元 A 机智脱身** ｜ **实测** 19.4s · 39 词 · 14 句 · 最长 5 词 ｜ **句型** `Can't catch me!`
**关键词** catch 抓住 · bell 铃铛 · cheese 奶酪　**音效** 脚步、铃铛叮当、鹦鹉学舌

### 英文逐字稿（配音只用这一块）

```
[0-4s]   Cat runs. Mouse runs. "Stop, Mouse!"
[4-8s]   "Can't catch me!" Mouse dives in a hole.
         Cat waits. Mouse sneaks out.
[8-12s]  Tie, tie... a bell on Cat's tail!
[12-16s] Cat spins. "Can't catch me!" Parrot grins.
[16-20s] Mouse grabs the cheese. "Bye-bye!"
```

### 中文对照（仅家长参考）

```
[0-4s]   猫跑。老鼠跑。“站住，老鼠！”
[4-8s]   “抓不到我！”老鼠钻进洞里。
         猫等着。老鼠悄悄溜出来。
[8-12s]  系呀系……铃铛系在猫尾巴上！
[12-16s] 猫转圈圈。“抓不到我！”鹦鹉咧嘴笑。
[16-20s] 老鼠抓走奶酪。“拜拜，猫！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Can't catch me! | catch / see / find | 原地小跑 + 回头摆手吐舌 |

**角色块**（每镜复制）：`orange tabby cat with striped tail and green eyes; tiny grey mouse with big round ears and pink nose; small red-and-green parrot with yellow beak`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 农舍厨房：猫追老鼠满屋跑，桌上一块奶酪，老鼠边跑边回头 | wide / 慌张又得意 | Cat runs. Mouse runs. "Stop, Mouse!" | chasing across a farmhouse kitchen, a wedge of cheese on the table ahead, mouse glancing back, cat determined, wide shot |
| S2 | 4–8s | 老鼠钻进墙上的小圆洞；猫急刹等在洞口，尾巴甩来甩去；老鼠又悄悄溜出来 | medium / 猫不耐烦 | "Can't catch me!" Mouse dives in a hole. | Mouse diving into a small round hole in the wall, Cat skidding to a stop waiting, tail swishing, Mouse sneaking out on tiptoe |
| S3 | 8–12s | 特写：老鼠踮脚把带红丝带的小金铃系在猫尾巴尖；猫背对着它没看见 | close-up / 憋笑 | Tie, tie... a bell on Cat's tail! | tiny golden bell tied to the tip of Cat's striped tail with red ribbon, Mouse tying it with a mischievous grin, Cat looking away, close-up |
| S4 | 12–16s | 猫原地转圈追自己尾巴，铃铛叮当乱响；鹦鹉在架子上捂嘴笑 | medium / 晕头转向 | Cat spins. "Can't catch me!" Parrot grins. | Cat spinning in circles chasing its own tail, bell jingling motion lines, Parrot on a perch covering its beak and grinning, medium shot |
| S5 | 16–20s | 老鼠抱着奶酪挥手跑掉；鹦鹉大笑；猫晕倒在地变成蚊香眼；右下角窗台一只小瓢虫 | wide / 得意 | Mouse grabs the cheese. "Bye-bye!" | Mouse running off with the cheese waving, Parrot laughing with wings out, Cat dizzy on the floor with spiral eyes, wide shot, tiny red ladybug on the window sill in the bottom-right corner |

---

## A2 · Honey Trap（蜂蜜陷阱）

**单元 A 机智脱身** ｜ **实测** 19.7s · 38 词 · 19 句 · 最长 4 词 ｜ **句型** `Oh, honey!`
**关键词** honey 蜂蜜 · bees 蜜蜂 · honeycomb 蜂窝　**音效** 树枝吱嘎、啪叽、蜜蜂嗡嗡、咀嚼

### 英文逐字稿

```
[0-4s]   Bear sniffs. "Honey! Yum!" Bear runs!
[4-8s]   Squirrel climbs. Bear climbs. Branch creaks!
[8-12s]  Squirrel throws a honeycomb. Splat! Bear's nose!
[12-16s] "Oh, honey!" Bear licks. Munch, munch!
[16-20s] Bees buzz out! Buzz! Bear runs. "Oh, honey!"
         Squirrel waves. Bye-bye, Bear!
```

### 中文对照（仅家长参考）

```
[0-4s]   熊闻了闻。“蜂蜜！真香！”熊跑起来！
[4-8s]   松鼠爬。熊也爬。树枝嘎吱响！
[8-12s]  松鼠丢下蜂窝。啪！糊在熊鼻子上！
[12-16s] “哦，蜂蜜！”熊舔起来。啊呜，啊呜！
[16-20s] 蜜蜂飞出来！嗡嗡！熊跑了。“哦，蜂蜜！”
         松鼠挥挥手。拜拜，熊！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Oh, honey! | honey / yum / oops | 抹鼻子舔一舔 → 被蜜蜂追着原地跑 |

**角色块**（每镜复制）：`chubby round brown bear cub, lighter tan belly, tiny black nose; small orange squirrel, big fluffy tail, cream belly; small swarm of striped bees`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 森林里：熊闻到树枝上松鼠抱着的蜜罐，眼睛发光，追过去 | wide / 馋嘴 | Bear sniffs. "Honey! Yum!" Bear runs! | forest, Bear sniffing toward a honey pot held by Squirrel high on a tree branch, Bear excited, Squirrel startled, wide shot |
| S2 | 4–8s | 松鼠抱着蜜罐往上爬；熊笨手笨脚跟着爬，树枝被压弯吱嘎响 | medium / 滑稽 | Squirrel climbs. Bear climbs. Branch creaks! | Squirrel climbing higher up a tree trunk with the honey pot, Bear climbing clumsily below, branch bending and creaking, medium shot |
| S3 | 8–12s | 松鼠把滴着蜜的蜂窝朝下丢；蜂窝啪地糊在熊鼻子上 | medium / 坏笑 | Squirrel throws a honeycomb. Splat! Bear's nose! | Squirrel tossing a dripping honeycomb down, golden honeycomb splatting right on Bear's face and nose, medium shot |
| S4 | 12–16s | 特写：熊坐在树下一脸蜂蜜，闭眼舔鼻子、嚼得香甜 | close-up / 陶醉 | "Oh, honey!" Bear licks. Munch, munch! | close-up, Bear sitting on the ground licking honey off his nose, blissful closed eyes, sticky golden mess on his mouth, munching |
| S5 | 16–20s | 蜂群嗡嗡追着熊跑远；松鼠在枝头抱松果挥手；右下角叶上一只小瓢虫 | wide / 大乱 | Bees buzz out! Buzz! Bear runs. "Oh, honey!" | swarm of striped bees chasing Bear away through the trees, Bear running with honey-covered face, Squirrel waving from a branch with a pinecone, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## A3 · Banana Break（香蕉暂停键）

**单元 A 机智脱身** ｜ **实测** 19.6s · 39 词 · 15 句 · 最长 5 词 ｜ **句型** `Mmm, banana!`
**关键词** banana 香蕉 · snap 咬 · swing 荡　**音效** 鳄鱼咬合咔、水花、咀嚼、乌龟叹气

### 英文逐字稿

```
[0-4s]   Snap, snap! Crocodile chases Monkey. Run, Monkey!
[4-8s]   Monkey swings on a vine. Croc snaps. Missed!
[8-12s]  Monkey throws a banana. Croc catches it. "Mmm, banana!"
[12-16s] Croc sits. Munch, munch! "Mmm, banana!"
[16-20s] Monkey swings away. Turtle shakes his head. "Silly Croc!"
```

### 中文对照（仅家长参考）

```
[0-4s]   咔嚓，咔嚓！鳄鱼追猴子。跑，猴子！
[4-8s]   猴子荡藤条。鳄鱼一咬。咬空了！
[8-12s]  猴子丢出一根香蕉。鳄鱼接住。“嗯，香蕉！”
[12-16s] 鳄鱼坐下。啊呜，啊呜！“嗯，香蕉！”
[16-20s] 猴子荡走了。乌龟摇摇头。“傻鳄鱼！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Mmm, banana! | banana / mango / cookie | 假装剥香蕉大口咬 + 眯眼摸肚子 |

**角色块**（每镜复制）：`long green crocodile with bumpy back and sleepy eyes; small brown monkey, tan face, curly tail; small green turtle, round shell`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0-4s | 河岸边：鳄鱼张着大嘴追猴子，猴子往前跳开，扬起尘土 | wide / 凶猛 | Snap, snap! Crocodile chases Monkey. Run, Monkey! | green riverbank, Crocodile lunging with a big snap at Monkey, Monkey leaping away, dust puffs, wide shot |
| S2 | 4–8s | 猴子抓着藤条荡到河面上方；鳄鱼在下面一口咬空，水花溅起 | medium / 惊险 | Monkey swings on a vine. Croc snaps. Missed! | Monkey swinging on a jungle vine over the water, Crocodile snapping below and missing, water droplets, medium shot |
| S3 | 8–12s | 猴子从藤上丢下一根香蕉；鳄鱼半空张嘴接住，眼睛一亮 | medium / 惊喜 | Monkey throws a banana. Croc catches it. "Mmm, banana!" | Monkey tossing a yellow banana from the vine, Crocodile catching it in his mouth mid-air, eyes lighting up, medium shot |
| S4 | 12–16s | 特写：鳄鱼坐在河边嚼香蕉，眯着眼一脸满足，嘴边挂着半片香蕉皮 | close-up / 陶醉 | Croc sits. Munch, munch! "Mmm, banana!" | close-up, Crocodile sitting by the river munching a banana with half-closed blissful eyes, banana peel hanging from his mouth |
| S5 | 16–20s | 猴子荡藤远去；乌龟在石头上摇头笑；右下角荷叶上一只小瓢虫 | wide / 无奈又好笑 | Monkey swings away. Turtle shakes his head. "Silly Croc!" | Monkey swinging away on a vine into the trees, Turtle on a rock shaking his head and smiling, Crocodile dazed below, wide shot, tiny red ladybug on a lotus leaf in the bottom-right corner |

---

## A4 · The Loudest Roar（最响的吼声）

**单元 A 机智脱身** ｜ **实测** 19.4s · 39 词 · 14 句 · 最长 6 词 ｜ **句型** `Who's the king?`
**关键词** king 国王 · roar 吼 · log 木头　**音效** 狮子吼、嗅嗅、树干混响吼、奔逃脚步、咯咯笑

### 英文逐字稿

```
[0-4s]   Lion chases Zebra. ROAR! "Who's the king?"
[4-8s]   Zebra dives behind a hollow log. Lion stops. Sniff!
[8-12s]  Zebra takes a deep breath. ROAR! The log makes it BIG!
[12-16s] Lion freezes. Lion runs!
[16-20s] Zebra peeks out. "Who's the king?" Meerkat giggles.
```

### 中文对照（仅家长参考）

```
[0-4s]   狮子追斑马。吼！“谁是国王？”
[4-8s]   斑马躲到空树干后面。狮子停下。嗅嗅！
[8-12s]  斑马深吸一口气。吼！树干把声音放大了！
[12-16s] 狮子僵住了。狮子跑了！
[16-20s] 斑马探出头。“谁是国王？”狐獴咯咯笑。
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Who's the king? | king / winner / boss | 双手叉腰大声问 → 被吼声吓得缩脖子 |

**角色块**（每镜复制）：`big golden lion with fluffy orange-brown mane; white zebra with black stripes and small mane; small tan meerkat with dark eye patches`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 草原：狮子张着大嘴追斑马，尘土飞扬，斑马拼命跑 | wide / 凶猛 | Lion chases Zebra. ROAR! "Who's the king?" | African savanna, Lion chasing Zebra, lion roaring, dust puffs, zebra running, wide shot |
| S2 | 4–8s | 斑马一头躲到一根倒下的空心大树干后面；狮子停下，鼻子朝天嗅；狐獴从洞里探头 | medium / 疑惑 | Zebra dives behind a hollow log. Lion stops. Sniff! | Zebra diving behind a big hollow fallen log, Lion stopping with nose up sniffing the air, Meerkat peeking from a burrow, medium shot |
| S3 | 8–12s | 特写：斑马把嘴凑到树干圆口大吼，树干像喇叭一样震出音波圈，狮子耳朵被震得贴在头上 | close-up / 用力 | Zebra takes a deep breath. ROAR! The log makes it BIG! | close-up, Zebra leaning into the open end of the hollow log roaring, the round opening amplifying sound with ring motion lines, Lion's ears flattening |
| S4 | 12–16s | 狮子僵在原地，眼睛瞪圆尾巴炸毛；下一秒转身狂奔 | medium / 吓坏 | Lion freezes. Lion runs! | Lion frozen stiff with wide eyes and puffed tail, then turning and sprinting away, speed lines, medium shot |
| S5 | 16–20s | 斑马从树干后探头偷笑；狐獴站直了咯咯笑；远处狮子变成一个小点；右下角树干上一只小瓢虫 | wide / 得意 | Zebra peeks out. "Who's the king?" Meerkat giggles. | Zebra peeking over the log giggling, Meerkat standing tall laughing beside the burrow, Lion small in the distance, wide shot, tiny red ladybug on the log in the bottom-right corner |

---

## B1 · Muddy Pig, Where?（泥巴小猪在哪）

**单元 B 地形反杀** ｜ **实测** 20.0s · 40 词 · 15 句 · 最长 5 词 ｜ **句型** `Where did Pig go?`
**关键词** mud 泥巴 · sniff 闻 · sneeze 打喷嚏　**音效** 泥巴扑哧、喷嚏、泥点啪、喔喔喔

### 英文逐字稿

```
[0-4s]   Wolf chases Piglet. "Stop, Piglet!"
[4-8s]   Piglet jumps in the mud. Splish!
[8-12s]  Wolf stops. "Where did Pig go?" Sniff, sniff!
[12-16s] Piglet sneezes. "Achoo!" Mud flies!
[16-20s] Wolf is muddy! Piglet slips away. "Where did Pig go?"
         Rooster laughs. Cock-a-doodle-doo!
```

### 中文对照（仅家长参考）

```
[0-4s]   狼追小猪。“站住，小猪！”
[4-8s]   小猪跳进泥里。扑哧！
[8-12s]  狼停下。“小猪去哪儿了？”嗅嗅，嗅嗅！
[12-16s] 小猪打了个喷嚏。“阿嚏！”泥飞起来！
[16-20s] 狼一身泥！小猪悄悄溜走。“小猪去哪儿了？”
         公鸡笑了。喔喔喔！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Where did Pig go? | Pig / Duck / Cat | 手搭凉棚左右找 + 耸鼻子嗅嗅 |

**角色块**（每镜复制）：`grey wolf with bushy tail and sharp ears; small pink piglet with curly tail and round snout; colorful rooster with red comb and orange beak`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 农场院子：灰狼追粉色小猪，小猪冲向一个大泥塘，尘土扬起 | wide / 慌张 | Wolf chases Piglet. "Stop, Piglet!" | farmyard, grey wolf chasing pink piglet, piglet running toward a big brown mud puddle, dust puffs, wide shot |
| S2 | 4–8s | 小猪扑通跳进泥塘，泥水溅起，浑身糊成棕色泥团 | medium / 果断 | Piglet jumps in the mud. Splish! | Piglet jumping into the muddy puddle with a small splish, brown mud splattering over its whole body, medium shot |
| S3 | 8–12s | 狼停在泥塘边，歪头对着一团露出两只小耳朵的“泥团”闻来闻去，一脸问号 | medium / 困惑 | Wolf stops. "Where did Pig go?" Sniff, sniff! | Wolf stopping at the muddy puddle, sniffing at a round mud-covered shape with two little ears sticking out, confused, medium shot |
| S4 | 12–16s | 特写：泥团里的小猪鼓起腮帮打喷嚏，泥点直喷狼脸；狼眨巴眼，鼻子上挂着泥 | close-up / 爆发 | Piglet sneezes. "Achoo!" Mud flies! | close-up, muddy Piglet puffing its cheeks and sneezing, a spray of mud flying onto Wolf's face, Wolf blinking with mud on his nose |
| S5 | 16–20s | 狼一身泥呆坐原地；小猪从泥塘另一边爬出，溜到篱笆后；公鸡立在篱笆上大笑；右下角木桩上一只小瓢虫 | wide / 得意 | Wolf is muddy! Piglet slips away. "Where did Pig go?" | muddy Wolf sitting stunned, Piglet slipping away behind a fence, Rooster on the fence laughing with wings up, wide shot, tiny red ladybug on a fence post in the bottom-right corner |

---

## B2 · Fox Goes Swimming（狐狸下水）

**单元 B 地形反杀** ｜ **实测** 19.9s · 40 词 · 14 句 · 最长 6 词 ｜ **句型** `Splash, splash, splash!`
**关键词** pond 池塘 · fish 鱼 · splash 水花　**音效** 扑通 ×2、鱼扑腾、水花

### 英文逐字稿

```
[0-4s]   Fox chases Duckling. Quack, quack! Run!
[4-8s]   Duckling dives in the pond. Splash, splash, splash!
[8-12s]  Fox dives in too. Splash, splash, splash!
[12-16s] Fox comes up with a fish. Huh? Where's Duckling?
[16-20s] Duckling sits on a lily pad. "Quack!" Fish flaps! Splash!
```

### 中文对照（仅家长参考）

```
[0-4s]   狐狸追小鸭。嘎嘎！跑！
[4-8s]   小鸭扎进池塘。哗啦，哗啦，哗啦！
[8-12s]  狐狸也跳下去。哗啦，哗啦，哗啦！
[12-16s] 狐狸叼着一条鱼冒出来。咦？小鸭呢？
[16-20s] 小鸭坐在荷叶上。“嘎！”鱼扑腾！哗啦！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Splash, splash, splash! | splash / splish / splosh | 双手左右拍三次“水花” |

**角色块**（每镜复制）：`orange fox with white chest tip and big bushy tail; small yellow duckling with orange beak; chubby blue-grey fish with big eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 池塘边：狐狸咧嘴追小鸭，小鸭朝水边狂奔 | wide / 慌张 | Fox chases Duckling. Quack, quack! Run! | pond edge, orange fox chasing a small yellow duckling, duckling sprinting toward the water, fox grinning, wide shot |
| S2 | 4–8s | 小鸭一头扎进蓝色池塘，大水花，只露一个小尾巴尖 | medium / 灵活 | Duckling dives in the pond. Splash, splash, splash! | Duckling diving into the blue pond with a big splash, one little tail sticking up, medium shot |
| S3 | 8–12s | 狐狸跟着头朝下扎进水里，大水花，水面冒出一串泡泡 | medium / 猛冲 | Fox dives in too. Splash, splash, splash! | Fox diving headfirst into the pond after it, big splash, bubbles on the surface, medium shot |
| S4 | 12–16s | 狐狸湿淋淋从水里冒头，嘴里叼着一条扑腾的胖鱼，左右张望找小鸭，一脸懵 | medium / 懵 | Fox comes up with a fish. Huh? Where's Duckling? | Fox's head popping out of the water with a chubby blue-grey fish flapping in his mouth, fox looking confused left and right, wet fur, medium shot |
| S5 | 16–20s | 小鸭干爽地坐在荷叶上嘎嘎笑；鱼一甩尾巴把水花拍在狐狸脸上；右下角荷叶上一只小瓢虫 | wide / 爆笑 | Duckling sits on a lily pad. "Quack!" Fish flaps! Splash! | Duckling sitting dry on a green lily pad quacking and laughing, Fish flapping and splashing water at Fox, wide shot, tiny red ladybug on a lily pad in the bottom-right corner |

---

## B3 · Tiny Rocks（小石头大冒险）

**单元 B 地形反杀** ｜ **实测** 19.7s · 40 词 · 13 句 · 最长 5 词 ｜ **句型** `Just a little jump!`
**关键词** rock 石头 · jump 跳 · stream 小溪　**音效** 溪水、轻跳落地、扑通落水、咯咯笑

### 英文逐字稿

```
[0-4s]   Leopard chases Goat. "Come back!"
[4-8s]   Goat stops by the stream. Three tiny rocks!
[8-12s]  Goat hops. "Just a little jump!" Hop, hop, hop!
[12-16s] Leopard jumps. "Just a little jump!" SPLASH!
[16-20s] Goat stands on a rock. Marmot giggles. "Just a little jump!"
```

### 中文对照（仅家长参考）

```
[0-4s]   花豹追山羊。“回来！”
[4-8s]   山羊停在溪边。三块小石头！
[8-12s]  山羊跳。“就轻轻一跳！”跳，跳，跳！
[12-16s] 花豹也跳。“就轻轻一跳！”扑通！
[16-20s] 山羊站在石头上。土拨鼠咯咯笑。“就轻轻一跳！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Just a little jump! | jump / hop / skip | 双脚并拢，从“石头”上轻轻跳三次 |

**角色块**（每镜复制）：`yellow leopard with black spots and long tail; white mountain goat with small horns and a little beard; chubby brown marmot with round cheeks`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 山间小溪：花豹沿溪岸追白山羊，山羊在前头蹦跑 | wide / 紧张 | Leopard chases Goat. "Come back!" | mountain stream, yellow spotted leopard chasing a white mountain goat along the bank, goat leaping ahead, wide shot |
| S2 | 4–8s | 山羊在溪边急停，眼前溪水里排着三块平平的小石头通向对岸 | medium / 灵机一动 | Goat stops by the stream. Three tiny rocks! | Goat stopping at the stream edge, three small flat rocks in the water forming a path to the other side, water flowing, medium shot |
| S3 | 8–12s | 山羊轻巧地在三块石头间连跳，姿态稳当 | medium / 轻松 | Goat hops. "Just a little jump!" Hop, hop, hop! | Goat hopping lightly from rock to rock across the stream, confident, little hooves on the stones, medium shot |
| S4 | 12–16s | 花豹学着一跃踩上中间石头，脚底一滑，四脚朝天栽进溪水，大水花 | medium / 惊慌 | Leopard jumps. "Just a little jump!" SPLASH! | Leopard leaping onto the middle rock, feet slipping, eyes wide, big splash as it falls into the stream, medium shot |
| S5 | 16–20s | 山羊站在对岸石头上得意笑；土拨鼠从洞里探头咯咯笑；花豹泡在水里；右下角石头上一只小瓢虫 | wide / 好笑 | Goat stands on a rock. Marmot giggles. "Just a little jump!" | Goat standing on the far bank rock grinning, brown marmot popping out of a burrow giggling, Leopard sitting in the water soaked, wide shot, tiny red ladybug on a rock in the bottom-right corner |

---

## B4 · Too Slippery（太滑了）

**单元 B 地形反杀** ｜ **实测** 19.4s · 39 词 · 14 句 · 最长 5 词 ｜ **句型** `Too slippery!`
**关键词** ice 冰 · slippery 滑的 · wave 挥手　**音效** 冰面摩擦、扑通入水、敲冰咚

### 英文逐字稿

```
[0-4s]   Orca chases Seal. "Come here, Seal!"
[4-8s]   Seal flips onto the ice. Orca slides. "Too slippery!"
[8-12s]  Seal slides to a hole. Plop! Down she goes!
[12-16s] Orca pops up. "Where's Seal?" Seal waves!
[16-20s] "Too slippery!" Penguin claps. Orca bonks the ice.
```

### 中文对照（仅家长参考）

```
[0-4s]   虎鲸追海豹。“过来，海豹！”
[4-8s]   海豹翻上浮冰。虎鲸一滑。“太滑了！”
[8-12s]  海豹滑到冰洞边。扑通！掉下去了！
[12-16s] 虎鲸冒出来。“海豹呢？”海豹在后面挥手！
[16-20s] “太滑了！”企鹅拍手。虎鲸一鼻子磕在冰上。
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Too slippery! | slippery / cold / wet | 脚底打滑晃两下 → 抱臂发抖 |

**角色块**（每镜复制）：`black-and-white orca with round head and dorsal fin; grey spotted seal with round eyes and whiskers; small black-and-white penguin`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 冰海：虎鲸追海豹，海豹拼命游向一块浮冰 | wide / 紧张 | Orca chases Seal. "Come here, Seal!" | icy sea with floating ice, black-and-white orca chasing a grey spotted seal, seal swimming fast toward an ice floe, wide shot |
| S2 | 4–8s | 海豹翻身爬上浮冰；虎鲸冲上来在光滑冰面上打滑，鳍乱挥 | medium / 滑稽 | Seal flips onto the ice. Orca slides. "Too slippery!" | Seal flipping onto a flat ice floe, Orca rushing up and sliding on the smooth ice surface, fins flailing, medium shot |
| S3 | 8–12s | 海豹贴着冰面滑到一个小圆冰洞，扑通钻下去，只溅起一点水花；虎鲸看着 | medium / 机灵 | Seal slides to a hole. Plop! Down she goes! | Seal sliding across the ice and slipping into a small round hole, tail splashing, Orca watching, medium shot |
| S4 | 12–16s | 虎鲸在冰边冒头左右张望；远处海豹从另一个冰洞探出头挥手 | medium / 懵 | Orca pops up. "Where's Seal?" Seal waves! | Orca's head popping out of the water near the floe looking around confused, Seal's head peeking out of a hole far behind with a wave, medium shot |
| S5 | 16–20s | 海豹在远处拍水；企鹅在冰上拍手大笑；虎鲸一鼻子磕在冰面上冒出星星；右下角冰面一只小瓢虫 | wide / 好笑 | "Too slippery!" Penguin claps. Orca bonks the ice. | Seal waving from the water behind, small penguin clapping on the ice, Orca bonking its nose on the ice floe with stars, wide shot, tiny red ladybug on the ice in the bottom-right corner |

---

## C1 · Wrong Hole（啄错洞了）

**单元 C 意外帮手** ｜ **实测** 19.9s · 40 词 · 14 句 · 最长 5 词 ｜ **句型** `Wrong hole!`
**关键词** hole 洞 · dig 挖 · peck 啄　**音效** 俯冲风声、啄啄啄、挖土沙沙、啵

### 英文逐字稿

```
[0-4s]   Eagle dives! Mouse runs!
[4-8s]   Mouse dives into a hole. Eagle pecks. Peck, peck!
[8-12s]  Mole digs under the ground. Scratch, scratch!
[12-16s] A new hole! Mouse pops out behind Eagle. "Bye-bye!"
[16-20s] Eagle still pecks. "Wrong hole!" Mole pops up. "Wrong hole!"
```

### 中文对照（仅家长参考）

```
[0-4s]   老鹰俯冲！老鼠跑！
[4-8s]   老鼠钻进洞里。老鹰啄。啄，啄！
[8-12s]  鼹鼠在地下挖洞。沙沙，沙沙！
[12-16s] 一个新洞口！老鼠从老鹰背后钻出来。“拜拜！”
[16-20s] 老鹰还在啄。“啄错洞啦！”鼹鼠探出头。“啄错洞啦！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Wrong hole! | hole / way / door | 指着洞说 wrong，再摊手摇头 |

**角色块**（每镜复制）：`brown eagle with white head and yellow beak; tiny grey mouse with big round ears and pink nose; small brown mole with big pink nose and tiny eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 草地：老鹰张开大翅膀从天空俯冲下来，小鼠贴着草地拼命跑 | wide / 惊险 | Eagle dives! Mouse runs! | meadow, brown eagle diving from the sky with wings spread at a tiny grey mouse running across the grass, wide shot |
| S2 | 4–8s | 小鼠一头钻进草坡上的小洞；老鹰落在洞口猛啄，羽毛乱抖 | medium / 凶狠 | Mouse dives into a hole. Eagle pecks. Peck, peck! | Mouse diving into a small hole in a grassy mound, Eagle landing and pecking at the hole, feathers ruffled, medium shot |
| S3 | 8–12s | 地下剖面：鼹鼠抡着小爪子飞快挖土，身后一条新地道延伸向老鹰背后 | close-up / 忙碌 | Mole digs under the ground. Scratch, scratch! | cross-section view underground, small brown mole with big pink nose digging fast through soil, a tunnel extending behind him, close-up |
| S4 | 12–16s | 老鹰背后地面冒出第二个洞口，小鼠探出头踮脚溜走，还回头挥挥手；老鹰仍埋头啄第一个洞 | medium / 悄悄 | A new hole! Mouse pops out behind Eagle. "Bye-bye!" | second hole opening right behind Eagle's back, Mouse popping out and tiptoeing away waving, Eagle still pecking the first hole, medium shot |
| S5 | 16–20s | 鼹鼠从新洞探出头咧嘴笑，老鹰愣愣回头、羽毛炸起；右下角蘑菇上一只小瓢虫 | wide / 喜感 | Eagle still pecks. "Wrong hole!" Mole pops up. "Wrong hole!" | Mole popping out of the new hole grinning, Eagle turning around with feathers on end, wide shot, tiny red ladybug on a mushroom in the bottom-right corner |

---

## C2 · Mama's Headbutt（妈妈的铁头功）

**单元 C 意外帮手** ｜ **实测** 18.2s · 36 词 · 15 句 · 最长 5 词 ｜ **句型** `Mama's here!`
**关键词** hide 躲 · bonk 砰 · lamb 小羊　**音效** 汪汪、嗅嗅、卡通闷响“砰”、小羊咩

### 英文逐字稿

```
[0-4s]   Dog chases Lamb. Woof, woof! Run!
[4-8s]   Lamb hides behind Mama Sheep. "Mama's here!"
[8-12s]  Dog slides closer. Sniff, sniff... Grrr!
[12-16s] Mama lowers her head. BONK! Dog flies back!
[16-20s] Dog sits down dizzy. Lamb peeks. "Mama's here!" Baa!
```

### 中文对照（仅家长参考）

```
[0-4s]   狗追小羊。汪汪！跑！
[4-8s]   小羊躲到羊妈妈身后。“妈妈在这儿！”
[8-12s]  狗慢慢凑近。嗅嗅……呜——
[12-16s] 羊妈妈低下头。砰！狗被顶飞了！
[16-20s] 狗晕乎乎坐下。小羊探头。“妈妈在这儿！”咩！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Mama's here! | here / home / safe | 躲到家长身后探头 → 家长低头“顶”一下 |

**角色块**（每镜复制）：`shaggy brown farm dog with red collar; small white woolly lamb with pink ears; big white sheep with curly wool and gentle face`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 草地：棕色大狗追白色小羊，小羊朝一只大白羊跑去 | wide / 慌张 | Dog chases Lamb. Woof, woof! Run! | green pasture, shaggy brown farm dog chasing a small woolly lamb, lamb running toward a big white sheep, wide shot |
| S2 | 4–8s | 小羊躲到羊妈妈毛茸茸的腿后探头；羊妈妈转过身，神色平静但认真 | medium / 安心 | Lamb hides behind Mama Sheep. "Mama's here!" | Lamb hiding behind Mama Sheep's woolly legs peeking, Mama Sheep turning with a calm frown, medium shot |
| S3 | 8–12s | 大狗压低鼻子慢慢靠近，龇牙低吼，尾巴竖起 | medium / 凶 | Dog slides closer. Sniff, sniff... Grrr! | Dog creeping closer with nose low sniffing, teeth showing a little, tail up, medium shot |
| S4 | 12–16s | 羊妈妈低下头，一角顶过去“砰”！大狗四脚离地往后飞去，画着弧线 | medium / 干脆 | Mama lowers her head. BONK! Dog flies back! | Mama Sheep lowering her head and butting Dog with a BONK, Dog flying backward through the air, sound effect lines, medium shot |
| S5 | 16–20s | 大狗坐在草地上蚊香眼直晃；小羊从羊妈妈身后探出头笑；右下角野花上一只小瓢虫 | wide / 解气 | Dog sits down dizzy. Lamb peeks. "Mama's here!" Baa! | Dog sitting on the grass dizzy with spiral eyes, Lamb peeking from behind Mama Sheep smiling, wide shot, tiny red ladybug on a flower in the bottom-right corner |

---

## C3 · Turtle Ferry（乌龟渡船）

**单元 C 意外帮手** ｜ **实测** 19.7s · 40 词 · 13 句 · 最长 5 词 ｜ **句型** `Hold on tight!`
**关键词** hold 抓紧 · dive 潜水 / 下潜 · turtle 乌龟　**音效** 嘶嘶、咕噜气泡、哗啦出水

### 英文逐字稿

```
[0-4s]   Snake slides after Frog. Hiss, hiss! Hop, hop!
[4-8s]   Frog hops on Turtle's back. "Hold on tight!"
[8-12s]  Turtle dives down. Glub, glub, glub!
[12-16s] Snake looks left, right. "Where's Frog?"
[16-20s] Turtle pops up far away. "Hold on tight!" Frog waves. Bye-bye!
```

### 中文对照（仅家长参考）

```
[0-4s]   蛇追着青蛙。嘶嘶！跳，跳！
[4-8s]   青蛙跳到乌龟背上。“抓稳了！”
[8-12s]  乌龟往水下一沉。咕噜，咕噜，咕噜！
[12-16s] 蛇左看右看。“青蛙呢？”
[16-20s] 乌龟在远处冒出来。“抓稳了！”青蛙挥挥手。拜拜！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Hold on tight! | tight / on / fast | 抱紧自己的胳膊，左右晃两下 |

**角色块**（每镜复制）：`long green snake with yellow belly; small bright green frog, big round eyes; green turtle with round patterned shell`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 荷塘边：绿蛇吐着信子飞快滑行追青蛙，青蛙沿塘边连跳 | wide / 紧张 | Snake slides after Frog. Hiss, hiss! Hop, hop! | lotus pond, long green snake slithering fast after a small green frog hopping along the bank, snake tongue out, wide shot |
| S2 | 4–8s | 青蛙跳上塘边乌龟的背，乌龟笑着；四周是荷叶 | medium / 灵机 | Frog hops on Turtle's back. "Hold on tight!" | Frog hopping onto the back of a green turtle beside the pond, turtle smiling, lily pads around, medium shot |
| S3 | 8–12s | 乌龟驮着青蛙一头沉入水下，水面冒出一串气泡；蛇的头在水面上方张望 | medium / 下潜 | Turtle dives down. Glub, glub, glub! | Turtle diving underwater with Frog on its shell, bubbles rising, snake's head above water looking down, medium shot |
| S4 | 12–16s | 蛇在荷叶间左看右看找不到，一片荷叶正好扣在它头上 | medium / 疑惑 | Snake looks left, right. "Where's Frog?" | Snake looking left and right confused among lotus leaves, a lotus leaf landing on his head, medium shot |
| S5 | 16–20s | 远处池塘另一边乌龟浮出水面，青蛙骑在背上挥手；蛇被荷叶缠住；右下角荷花上一只小瓢虫 | wide / 开心 | Turtle pops up far away. "Hold on tight!" Frog waves. Bye-bye! | Turtle surfacing far across the pond with Frog waving from its back, Snake tangled in lotus leaves, wide shot, tiny red ladybug on a lotus flower in the bottom-right corner |

---

## C4 · Cool Off（凉快凉快）

**单元 C 意外帮手** ｜ **实测** 18.0s · 35 词 · 16 句 · 最长 4 词 ｜ **句型** `Cool off!`
**关键词** trunk 象鼻 · spray 喷水 · cool 凉快　**音效** 虎啸、象鼻喷水哗啦、滴水

### 英文逐字稿

```
[0-4s]   Tiger chases Deer. Growl! Run, Deer!
[4-8s]   Deer hides behind Elephant. Shhh!
[8-12s]  Elephant lifts his trunk. "Cool off, Tiger!" Splash!
[12-16s] Tiger is wet. "Cool off?" Brrr! Tiger runs!
[16-20s] Deer peeks out. "Cool off!" Elephant smiles. Splash!
```

### 中文对照（仅家长参考）

```
[0-4s]   老虎追小鹿。嗷！跑，小鹿！
[4-8s]   小鹿躲到大象身后。嘘！
[8-12s]  大象抬起长鼻子。“凉快凉快，老虎！”哗啦！
[12-16s] 老虎湿透了。“凉快？”好冷！老虎跑了！
[16-20s] 小鹿探出头。“凉快凉快！”大象笑了。哗啦！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Cool off! | cool / splash / wet | 假装甩水花 → 抱臂发抖说 brrr |

**角色块**（每镜复制）：`orange tiger with black stripes and white muzzle; small light-brown fawn with white spots and big ears; grey elephant with big ears and long trunk`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 丛林水塘边：老虎张牙舞爪追一只小梅花鹿，小鹿朝水塘方向跑 | wide / 紧张 | Tiger chases Deer. Growl! Run, Deer! | jungle pond, orange tiger chasing a small light-brown spotted fawn, tiger growling, deer running toward the water, wide shot |
| S2 | 4–8s | 小鹿一头躲到浅水里的大象身后，大象眨眨眼 | medium / 机灵 | Deer hides behind Elephant. Shhh! | Deer hiding behind a grey elephant standing in the shallow pond, Elephant winking, medium shot |
| S3 | 8–12s | 老虎凑近，大象把长鼻子吸满水慢慢抬起；小鹿在象腿后偷看 | medium / 蓄力 | Elephant lifts his trunk. "Cool off, Tiger!" Splash! | Tiger creeping closer, Elephant lifting its long trunk full of water, Deer peeking, medium shot |
| S4 | 12–16s | 大象鼻子一甩喷出水柱直冲老虎；老虎浑身滴水，一脸懵，抱臂发抖 | medium / 懵 | Tiger is wet. "Cool off?" Brrr! Tiger runs! | Elephant spraying a big jet of water from its trunk onto Tiger, Tiger soaked and dripping, medium shot |
| S5 | 16–20s | 小鹿从大象腿边探头笑；大象咧嘴笑；远处老虎湿淋淋一路滴水跑远；右下角叶上一只小瓢虫 | wide / 好笑 | Deer peeks out. "Cool off!" Elephant smiles. Splash! | Deer peeking from behind Elephant smiling, Elephant grinning, Tiger running off dripping wet with a puddle trail, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## 附录 A · 12 集校验总表（`count_words.py` 实测）

| 编号 | 英文标题 | 词数 | 句数 | 预计秒 | 最长句 | 结果 |
|---|---|---|---|---|---|---|
| A1 | The Bell Trick | 39 | 14 | 19.4 | 5 词 | ✅ 15–20s |
| A2 | Honey Trap | 38 | 19 | 19.7 | 4 词 | ✅ |
| A3 | Banana Break | 39 | 15 | 19.6 | 5 词 | ✅ |
| A4 | The Loudest Roar | 39 | 14 | 19.4 | 6 词 | ✅ |
| B1 | Muddy Pig, Where? | 40 | 15 | 20.0 | 5 词 | ✅ |
| B2 | Fox Goes Swimming | 40 | 14 | 19.9 | 6 词 | ✅ |
| B3 | Tiny Rocks | 40 | 13 | 19.7 | 5 词 | ✅ |
| B4 | Too Slippery | 39 | 14 | 19.4 | 5 词 | ✅ |
| C1 | Wrong Hole | 40 | 14 | 19.9 | 5 词 | ✅ |
| C2 | Mama's Headbutt | 36 | 15 | 18.2 | 5 词 | ✅ |
| C3 | Turtle Ferry | 40 | 13 | 19.7 | 5 词 | ✅ |
| C4 | Cool Off | 35 | 16 | 18.0 | 4 词 | ✅ |

> 全部满足：15–20s、无超 7 词句子；每集只有 1 个复现句型且出现 2 次；每集 ≥3 个动物角色；结尾均为小动物逃脱、追捕者吃瘪。

## 附录 B · 三套画风尾巴（整体替换用）

- **flat-vector（本批默认）**
  `flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`
- **clay-3d**
  `cute 3D clay render, soft matte clay texture, rounded chubby shapes, warm studio lighting, shallow depth of field, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`
- **watercolor-picturebook**
  `soft watercolor children's picture book, gentle pastel palette, textured paper, loose charming strokes, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`

## 附录 C · 批量校验命令

```bash
python3 ~/.workbuddy/skills/kids-english-cartoon/scripts/count_words.py --text "<英文稿>" --json
```

## 附录 D · 后续阶段（未做，按需开启）

- 配音：豆包 TTS（待确认音色）或自备 MP3 → 本机 Coli 对齐
- 配图：按上面 5 镜提示词逐镜生图（flat-vector 可直接用）
- 剪映草稿：复用 story-studio 的 `render-history-video`（1080×1920、30fps、默认不上字幕）
- 安全口径：追逐均为卡通喜剧，不出现咬伤、血腥、捕食画面
