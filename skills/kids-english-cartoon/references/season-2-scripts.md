# 英语儿童卡通动物故事 · 第二季 12 集角色对白逐字稿与分镜脚本

**Animal Antics S2 · 快跑！追逐反转季（Chase & Twist）· 对白版 v2**

- 依据技能：`kids-english-cartoon`（原创虚构动物童话，不涉及史实核查）
- **台词形式**：全部为角色之间对白（无旁白叙述）；方括号 `[...]` 是动作 / 音效提示，**不配音**；配音只读「英文对白稿」
- 规格：15–20 秒 / 每集 5 镜 / 每集 1 个复现句型 / 每句 ≤7 词 / 每集 ≥3 个动物角色
- 校验：`scripts/count_words.py --dialogue`（自动忽略 `Cat:` 这类角色名，按 2.25 词/秒 + 句间停 0.15s 估算），12 集全部 `in_range=true`、无超长句
- **画风假设**：分镜提示词按 `flat-vector`（扁平矢量卡通）写；换 `clay-3d` 或 `watercolor-picturebook` 整体替换每集「风格尾巴」即可（文末附录 B）
- **提示词组装公式**：`角色块 + 本镜提示词 + 风格尾巴`（每集给一次角色块，每镜原样复制）
- **时间**：分镜时间按实测秒数取整（各集 16–20s，见附录 A）
- **使用边界**：中文对照只作家长参考，不配音、不上屏

---

## A1 · The Bell Trick（铃铛妙计）

**单元 A 机智脱身** ｜ **实测** 18.2s · 36 词 · 15 句 · 最长 3 词 ｜ **句型** `Can't catch me!`
**关键词** catch 抓住 · bell 铃铛 · cheese 奶酪　**音效** 脚步、铃铛叮当、鹦鹉学舌

### 英文对白稿（配音只用这一块）

```
[0–4s]
Cat: Stop, Mouse!
Mouse: Can't catch me!

[4–7s]
Cat: Come back here!
Mouse: Can't catch me! [dive into a hole]
Cat: Huh? Where are you?

[7–11s]
[Cat waits. Mouse sneaks out with a bell.]
Mouse: Tie, tie... a bell!

[11–14s]
Cat: What's that jingle?
Parrot: Jingle, jingle!
Mouse: [grins] Ha, ha!

[14–18s]
Cat: My tail! Stop it!
Mouse: Bye-bye, Cat! [grabs cheese]
Parrot: Can't catch me!
```

### 中文对照（仅家长参考）

```
[0–4s]
猫：站住，老鼠！
老鼠：抓不到我！
[4–7s]
猫：给我回来！
老鼠：抓不到我！[钻进洞里]
猫：咦？你在哪儿？
[7–11s]
[猫守着洞口。老鼠悄悄溜出来，手里拿着铃铛。]
老鼠：系呀系……一个铃铛！
[11–14s]
猫：什么声音叮当响？
鹦鹉：叮当，叮当！
老鼠：[偷笑] 哈哈！
[14–18s]
猫：我的尾巴！别响了！
老鼠：拜拜，猫！[抓起奶酪]
鹦鹉：抓不到我！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Can't catch me! | catch / see / find | 原地小跑 + 回头摆手吐舌 |

**角色块**（每镜复制）：`orange tabby cat with striped tail and green eyes; tiny grey mouse with big round ears and pink nose; small red-and-green parrot with yellow beak`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 农舍厨房：猫追老鼠满屋跑，桌上一块奶酪，老鼠边跑边回头 | wide / 慌张又得意 | Cat: Stop, Mouse! | chasing across a farmhouse kitchen, a wedge of cheese on the table ahead, mouse glancing back, cat determined, wide shot |
| S2 | 4–7s | 老鼠钻进墙上的小圆洞；猫急刹等在洞口，尾巴甩来甩去；老鼠又悄悄溜出来 | medium / 猫不耐烦 | Mouse: Can't catch me! [dive] | Mouse diving into a small round hole in the wall, Cat skidding to a stop waiting, tail swishing, Mouse sneaking out on tiptoe |
| S3 | 7–11s | 特写：老鼠踮脚把带红丝带的小金铃系在猫尾巴尖；猫背对着它没看见 | close-up / 憋笑 | Mouse: Tie, tie... a bell! | tiny golden bell tied to the tip of Cat's striped tail with red ribbon, Mouse tying it with a mischievous grin, Cat looking away, close-up |
| S4 | 11–14s | 猫原地转圈追自己尾巴，铃铛叮当乱响；鹦鹉在架子上捂嘴笑 | medium / 晕头转向 | Cat: What's that jingle? | Cat spinning in circles chasing its own tail, bell jingling motion lines, Parrot on a perch covering its beak and grinning, medium shot |
| S5 | 14–18s | 老鼠抱着奶酪挥手跑掉；鹦鹉大笑；猫晕倒在地变成蚊香眼；右下角窗台一只小瓢虫 | wide / 得意 | Cat: My tail! Stop it! | Mouse running off with the cheese waving, Parrot laughing with wings out, Cat dizzy on the floor with spiral eyes, wide shot, tiny red ladybug on the window sill in the bottom-right corner |

---

## A2 · Honey Trap（蜂蜜陷阱）

**单元 A 机智脱身** ｜ **实测** 16.3s · 32 词 · 14 句 · 最长 4 词 ｜ **句型** `Oh, honey!`
**关键词** honey 蜂蜜 · bees 蜜蜂 · honeycomb 蜂窝　**音效** 树枝吱嘎、啪叽、蜜蜂嗡嗡、咀嚼

### 英文对白稿（配音只用这一块）

```
[0–3s]
Bear: Sniff, sniff... honey!
Squirrel: Go away, Bear!
Bear: I want that honey!

[3–6s]
Squirrel: Climb higher, Bear!
Bear: I'm coming!

[6–10s]
Squirrel: Catch this! [throws honeycomb]
Bear: Oh, honey! [splat]

[10–13s]
Bear: Oh, honey! So sweet!
[Bear licks and munches]

[13–16s]
Bear: Oh, honey... ow!
Bee: Buzz off, Bear!
Squirrel: Bye-bye, Bear!
```

### 中文对照（仅家长参考）

```
[0–3s]
熊：嗅嗅……蜂蜜！
松鼠：走开，熊！
熊：我要那罐蜂蜜！
[3–6s]
松鼠：再爬高点呀，熊！
熊：我来啦！
[6–10s]
松鼠：接住这个！[丢下蜂窝]
熊：哦，蜂蜜！[啪]
[10–13s]
熊：哦，蜂蜜！真甜！
[熊舔了舔，嚼起来]
[13–16s]
熊：哦，蜂蜜……哎哟！
蜜蜂：滚开，熊！
松鼠：拜拜，熊！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Oh, honey! | honey / yum / oops | 抹鼻子舔一舔 → 被蜜蜂追着原地跑 |

**角色块**（每镜复制）：`chubby round brown bear cub, lighter tan belly, tiny black nose; small orange squirrel, big fluffy tail, cream belly; small swarm of striped bees`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 森林里：熊闻到树枝上松鼠抱着的蜜罐，眼睛发光，追过去 | wide / 馋嘴 | Bear: Sniff, sniff... honey! | forest, Bear sniffing toward a honey pot held by Squirrel high on a tree branch, Bear excited, Squirrel startled, wide shot |
| S2 | 3–6s | 松鼠抱着蜜罐往上爬；熊笨手笨脚跟着爬，树枝被压弯吱嘎响 | medium / 滑稽 | Squirrel: Climb higher, Bear! | Squirrel climbing higher up a tree trunk with the honey pot, Bear climbing clumsily below, branch bending and creaking, medium shot |
| S3 | 6–10s | 松鼠把滴着蜜的蜂窝朝下丢；蜂窝啪地糊在熊鼻子上 | medium / 坏笑 | Squirrel: Catch this! | Squirrel tossing a dripping honeycomb down, golden honeycomb splatting right on Bear's face and nose, medium shot |
| S4 | 10–13s | 特写：熊坐在树下一脸蜂蜜，闭眼舔鼻子、嚼得香甜 | close-up / 陶醉 | Bear: Oh, honey! So sweet! | close-up, Bear sitting on the ground licking honey off his nose, blissful closed eyes, sticky golden mess on his mouth, munching |
| S5 | 13–16s | 蜂群嗡嗡追着熊跑远；松鼠在枝头抱松果挥手；右下角叶上一只小瓢虫 | wide / 大乱 | Bear: Oh, honey... ow! | swarm of striped bees chasing Bear away through the trees, Bear running with honey-covered face, Squirrel waving from a branch with a pinecone, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## A3 · Banana Break（香蕉暂停键）

**单元 A 机智脱身** ｜ **实测** 18.0s · 34 词 · 19 句 · 最长 3 词 ｜ **句型** `Mmm, banana!`
**关键词** banana 香蕉 · snap 咬 · swing 荡　**音效** 鳄鱼咬合咔、水花、咀嚼、乌龟叹气

### 英文对白稿（配音只用这一块）

```
[0–4s]
Croc: Come here, Monkey!
Monkey: No way, Croc!
Croc: Snap, snap!

[4–7s]
Monkey: Swing, vine, swing!
Croc: Got you! ...Missed!
Monkey: Too slow, Croc!

[7–11s]
Monkey: Catch! [throws banana]
Croc: Mmm, banana!

[11–14s]
Croc: Mmm, banana! Yum!
Turtle: Croc? Hello?
Croc: Shhh... eating!

[14–18s]
Monkey: Bye-bye, Croc!
Turtle: Silly Croc!
Croc: Mmm... banana!
```

### 中文对照（仅家长参考）

```
[0–4s]
鳄鱼：过来，猴子！
猴子：想得美，鳄鱼！
鳄鱼：咔嚓，咔嚓！
[4–7s]
猴子：荡呀荡藤条！
鳄鱼：抓到你了！……没抓到！
猴子：太慢啦，鳄鱼！
[7–11s]
猴子：接住！[丢香蕉]
鳄鱼：嗯，香蕉！
[11–14s]
鳄鱼：嗯，香蕉！好吃！
乌龟：鳄鱼？喂？
鳄鱼：嘘……吃东西呢！
[14–18s]
猴子：拜拜，鳄鱼！
乌龟：傻鳄鱼！
鳄鱼：嗯……香蕉！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Mmm, banana! | banana / mango / cookie | 假装剥香蕉大口咬 + 眯眼摸肚子 |

**角色块**（每镜复制）：`long green crocodile with bumpy back and sleepy eyes; small brown monkey, tan face, curly tail; small green turtle, round shell`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 河岸边：鳄鱼张着大嘴追猴子，猴子往前跳开，扬起尘土 | wide / 凶猛 | Croc: Come here, Monkey! | green riverbank, Crocodile lunging with a big snap at Monkey, Monkey leaping away, dust puffs, wide shot |
| S2 | 4–7s | 猴子抓着藤条荡到河面上方；鳄鱼在下面一口咬空，水花溅起 | medium / 惊险 | Monkey: Swing, vine, swing! | Monkey swinging on a jungle vine over the water, Crocodile snapping below and missing, water droplets, medium shot |
| S3 | 7–11s | 猴子从藤上丢下一根香蕉；鳄鱼半空张嘴接住，眼睛一亮 | medium / 惊喜 | Monkey: Catch! | Monkey tossing a yellow banana from the vine, Crocodile catching it in his mouth mid-air, eyes lighting up, medium shot |
| S4 | 11–14s | 特写：鳄鱼坐在河边嚼香蕉，眯着眼一脸满足，嘴边挂着半片香蕉皮 | close-up / 陶醉 | Croc: Mmm, banana! Yum! | close-up, Crocodile sitting by the river munching a banana with half-closed blissful eyes, banana peel hanging from his mouth |
| S5 | 14–18s | 猴子荡藤远去；乌龟在石头上摇头笑；右下角荷叶上一只小瓢虫 | wide / 无奈又好笑 | Monkey: Bye-bye, Croc! | Monkey swinging away on a vine into the trees, Turtle on a rock shaking his head and smiling, Crocodile dazed below, wide shot, tiny red ladybug on a lotus leaf in the bottom-right corner |

---

## A4 · The Loudest Roar（最响的吼声）

**单元 A 机智脱身** ｜ **实测** 17.2s · 33 词 · 17 句 · 最长 3 词 ｜ **句型** `Who's the king?`
**关键词** king 国王 · roar 吼 · log 木头　**音效** 狮子吼、嗅嗅、树干混响吼、奔逃脚步、咯咯笑

### 英文对白稿（配音只用这一块）

```
[0–3s]
Lion: ROAR! Who's the king?
Zebra: Not you, Lion!
Lion: Yes, me!

[3–7s]
Lion: Stop, Zebra!
[Zebra dives behind a hollow log]
Lion: Hmm? Where are you?

[7–10s]
Zebra: [into the log] ROAR!
[The log echoes: ROAR!]
Zebra: Hear that, Lion?

[10–14s]
Lion: Who's THAT?
Meerkat: Run, Lion, run!
Lion: Waaah! Help!

[14–17s]
Zebra: Who's the king?
Meerkat: Ha-ha! Zebra!
Zebra: ROAR!
```

### 中文对照（仅家长参考）

```
[0–3s]
狮子：吼——！谁是国王？
斑马：不是你，狮子！
狮子：就是我！
[3–7s]
狮子：站住，斑马！
[斑马躲到空心树干后]
狮子：嗯？你在哪儿？
[7–10s]
斑马：[对着树干] 吼——！
[树干回声：吼——！]
斑马：听见了吗，狮子？
[10–14s]
狮子：那是什么声音？！
狐獴：快跑，狮子，快跑！
狮子：哇啊！救命！
[14–17s]
斑马：谁是国王？
狐獴：哈哈！斑马！
斑马：吼——！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Who's the king? | king / winner / boss | 双手叉腰大声问 → 被吼声吓得缩脖子 |

**角色块**（每镜复制）：`big golden lion with fluffy orange-brown mane; white zebra with black stripes and small mane; small tan meerkat with dark eye patches`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 草原：狮子张着大嘴追斑马，尘土飞扬，斑马拼命跑 | wide / 凶猛 | Lion: ROAR! Who's the king? | African savanna, Lion chasing Zebra, lion roaring, dust puffs, zebra running, wide shot |
| S2 | 3–7s | 斑马一头躲到一根倒下的空心大树干后面；狮子停下，鼻子朝天嗅；狐獴从洞里探头 | medium / 疑惑 | Lion: Stop, Zebra! | Zebra diving behind a big hollow fallen log, Lion stopping with nose up sniffing the air, Meerkat peeking from a burrow, medium shot |
| S3 | 7–10s | 特写：斑马把嘴凑到树干圆口大吼，树干像喇叭一样震出音波圈，狮子耳朵被震得贴在头上 | close-up / 用力 | Zebra: [into the log] ROAR! | close-up, Zebra leaning into the open end of the hollow log roaring, the round opening amplifying sound with ring motion lines, Lion's ears flattening |
| S4 | 10–14s | 狮子僵在原地，眼睛瞪圆尾巴炸毛；下一秒转身狂奔 | medium / 吓坏 | Lion: Who's THAT? | Lion frozen stiff with wide eyes and puffed tail, then turning and sprinting away, speed lines, medium shot |
| S5 | 14–17s | 斑马从树干后探头偷笑；狐獴站直了咯咯笑；远处狮子变成一个小点；右下角树干上一只小瓢虫 | wide / 得意 | Zebra: Who's the king? | Zebra peeking over the log giggling, Meerkat standing tall laughing beside the burrow, Lion small in the distance, wide shot, tiny red ladybug on the log in the bottom-right corner |

---

## B1 · Muddy Pig, Where?（泥巴小猪在哪）

**单元 B 地形反杀** ｜ **实测** 19.9s · 38 词 · 20 句 · 最长 4 词 ｜ **句型** `Where did Pig go?`
**关键词** mud 泥巴 · sniff 闻 · sneeze 打喷嚏　**音效** 泥巴扑哧、喷嚏、泥点啪、喔喔喔

### 英文对白稿（配音只用这一块）

```
[0–4s]
Wolf: Stop, Piglet!
Piglet: No, no, no!
Wolf: I'll get you!

[4–8s]
Piglet: Splish, splash! [jumps in mud]
Wolf: Huh? Where?

[8–12s]
Wolf: Where did Pig go?
Wolf: Sniff... sniff...
Wolf: Hmm... nothing!

[12–16s]
Piglet: Achoo!
Wolf: Ugh! Mud!
Wolf: My face!

[16–20s]
Wolf: Where did Pig go?
Rooster: Ha-ha! Cock-a-doodle-doo!
Piglet: Oink! Bye-bye!
```

### 中文对照（仅家长参考）

```
[0–4s]
狼：站住，小猪！
小猪：不，不，不！
狼：我要抓住你！
[4–8s]
小猪：扑哧，啪啦！[跳进泥里]
狼：咦？跑哪儿了？
[8–12s]
狼：小猪去哪儿了？
狼：嗅嗅……嗅嗅……
狼：嗯……什么也没有！
[12–16s]
小猪：阿嚏！
狼：呃啊！泥！
狼：我的脸！
[16–20s]
狼：小猪去哪儿了？
公鸡：哈哈！喔喔喔！
小猪：哼唧！拜拜！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Where did Pig go? | Pig / Duck / Cat | 手搭凉棚左右找 + 耸鼻子嗅嗅 |

**角色块**（每镜复制）：`grey wolf with bushy tail and sharp ears; small pink piglet with curly tail and round snout; colorful rooster with red comb and orange beak`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 农场院子：灰狼追粉色小猪，小猪冲向一个大泥塘，尘土扬起 | wide / 慌张 | Wolf: Stop, Piglet! | farmyard, grey wolf chasing pink piglet, piglet running toward a big brown mud puddle, dust puffs, wide shot |
| S2 | 4–8s | 小猪扑通跳进泥塘，泥水溅起，浑身糊成棕色泥团 | medium / 果断 | Piglet: Splish, splash! | Piglet jumping into the muddy puddle with a small splish, brown mud splattering over its whole body, medium shot |
| S3 | 8–12s | 狼停在泥塘边，歪头对着一团露出两只小耳朵的“泥团”闻来闻去，一脸问号 | medium / 困惑 | Wolf: Where did Pig go? | Wolf stopping at the muddy puddle, sniffing at a round mud-covered shape with two little ears sticking out, confused, medium shot |
| S4 | 12–16s | 特写：泥团里的小猪鼓起腮帮打喷嚏，泥点直喷狼脸；狼眨巴眼，鼻子上挂着泥 | close-up / 爆发 | Piglet: Achoo! | close-up, muddy Piglet puffing its cheeks and sneezing, a spray of mud flying onto Wolf's face, Wolf blinking with mud on his nose |
| S5 | 16–20s | 狼一身泥呆坐原地；小猪从泥塘另一边爬出，溜到篱笆后；公鸡立在篱笆上大笑；右下角木桩上一只小瓢虫 | wide / 得意 | Wolf: Where did Pig go? | muddy Wolf sitting stunned, Piglet slipping away behind a fence, Rooster on the fence laughing with wings up, wide shot, tiny red ladybug on a fence post in the bottom-right corner |

---

## B2 · Fox Goes Swimming（狐狸下水）

**单元 B 地形反杀** ｜ **实测** 18.3s · 35 词 · 18 句 · 最长 3 词 ｜ **句型** `Splash, splash, splash!`
**关键词** pond 池塘 · fish 鱼 · splash 水花　**音效** 扑通 ×2、鱼扑腾、水花

### 英文对白稿（配音只用这一块）

```
[0–4s]
Fox: Stop, Duckling!
Duckling: Quack, quack! No!
Fox: I'll get you!

[4–7s]
Duckling: Splash, splash, splash! [dives]
Fox: I'm coming!

[7–11s]
Fox: Splash, splash, splash! [dives]
[Duckling swims away]
Fox: Got you? Huh?

[11–14s]
Fox: Huh? A fish?
Fish: Blub, blub!
Fish: Let me go!

[14–18s]
Duckling: Quack! Over here!
Fish: [flaps] Splash!
Fox: Where?
Duckling: Bye-bye, Fox!
```

### 中文对照（仅家长参考）

```
[0–4s]
狐狸：站住，小鸭！
小鸭：嘎嘎！不要！
狐狸：我要抓住你！
[4–7s]
小鸭：哗啦，哗啦，哗啦！[扎进水里]
狐狸：我来啦！
[7–11s]
狐狸：哗啦，哗啦，哗啦！[也跳下水]
[小鸭游走了]
狐狸：抓到了吗？咦？
[11–14s]
狐狸：咦？一条鱼？
鱼：咕噜，咕噜！
鱼：放开我！
[14–18s]
小鸭：嘎！我在这儿！
鱼：[扑腾] 哗啦！
狐狸：在哪儿？
小鸭：拜拜，狐狸！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Splash, splash, splash! | splash / splish / splosh | 双手左右拍三次“水花” |

**角色块**（每镜复制）：`orange fox with white chest tip and big bushy tail; small yellow duckling with orange beak; chubby blue-grey fish with big eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 池塘边：狐狸咧嘴追小鸭，小鸭朝水边狂奔 | wide / 慌张 | Fox: Stop, Duckling! | pond edge, orange fox chasing a small yellow duckling, duckling sprinting toward the water, fox grinning, wide shot |
| S2 | 4–7s | 小鸭一头扎进蓝色池塘，大水花，只露一个小尾巴尖 | medium / 灵活 | Duckling: Splash, splash, splash! | Duckling diving into the blue pond with a big splash, one little tail sticking up, medium shot |
| S3 | 7–11s | 狐狸跟着头朝下扎进水里，大水花，水面冒出一串泡泡 | medium / 猛冲 | Fox: Splash, splash, splash! | Fox diving headfirst into the pond after it, big splash, bubbles on the surface, medium shot |
| S4 | 11–14s | 狐狸湿淋淋从水里冒头，嘴里叼着一条扑腾的胖鱼，左右张望找小鸭，一脸懵 | medium / 懵 | Fox: Huh? A fish? | Fox's head popping out of the water with a chubby blue-grey fish flapping in his mouth, fox looking confused left and right, wet fur, medium shot |
| S5 | 14–18s | 小鸭干爽地坐在荷叶上嘎嘎笑；鱼一甩尾巴把水花拍在狐狸脸上；右下角荷叶上一只小瓢虫 | wide / 爆笑 | Duckling: Quack! Over here! | Duckling sitting dry on a green lily pad quacking and laughing, Fish flapping and splashing water at Fox, wide shot, tiny red ladybug on a lily pad in the bottom-right corner |

---

## B3 · Tiny Rocks（小石头大冒险）

**单元 B 地形反杀** ｜ **实测** 17.5s · 35 词 · 13 句 · 最长 4 词 ｜ **句型** `Just a little jump!`
**关键词** rock 石头 · jump 跳 · stream 小溪　**音效** 溪水、轻跳落地、扑通落水、咯咯笑

### 英文对白稿（配音只用这一块）

```
[0–4s]
Leopard: Come back, Goat!
Goat: Just a little jump! [hops]

[4–7s]
Leopard: Huh? Tiny rocks?
Goat: Hop, hop, hop!

[7–11s]
Leopard: Wait for me!
Goat: Come on, slowpoke!

[11–14s]
Leopard: Just a little jump! [jumps]
[SPLASH!]
Goat: Oops!

[14–18s]
Marmot: Ha-ha! Just a little jump!
Goat: Bye-bye, Leopard!
Leopard: So cold!
```

### 中文对照（仅家长参考）

```
[0–4s]
花豹：回来，山羊！
山羊：就轻轻一跳！[跳]
[4–7s]
花豹：咦？这么小的石头？
山羊：跳，跳，跳！
[7–11s]
花豹：等等我！
山羊：快来呀，慢吞吞！
[11–14s]
花豹：就轻轻一跳！[起跳]
[扑通！]
山羊：哎呀！
[14–18s]
土拨鼠：哈哈！就轻轻一跳！
山羊：拜拜，花豹！
花豹：好冷！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Just a little jump! | jump / hop / skip | 双脚并拢，从“石头”上轻轻跳三次 |

**角色块**（每镜复制）：`yellow leopard with black spots and long tail; white mountain goat with small horns and a little beard; chubby brown marmot with round cheeks`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 山间小溪：花豹沿溪岸追白山羊，山羊在前头蹦跑 | wide / 紧张 | Leopard: Come back, Goat! | mountain stream, yellow spotted leopard chasing a white mountain goat along the bank, goat leaping ahead, wide shot |
| S2 | 4–7s | 山羊在溪边急停，眼前溪水里排着三块平平的小石头通向对岸 | medium / 灵机一动 | Leopard: Huh? Tiny rocks? | Goat stopping at the stream edge, three small flat rocks in the water forming a path to the other side, water flowing, medium shot |
| S3 | 7–11s | 山羊轻巧地在三块石头间连跳，姿态稳当 | medium / 轻松 | Leopard: Wait for me! | Goat hopping lightly from rock to rock across the stream, confident, little hooves on the stones, medium shot |
| S4 | 11–14s | 花豹学着一跃踩上中间石头，脚底一滑，四脚朝天栽进溪水，大水花 | medium / 惊慌 | Leopard: Just a little jump! | Leopard leaping onto the middle rock, feet slipping, eyes wide, big splash as it falls into the stream, medium shot |
| S5 | 14–18s | 山羊站在对岸石头上得意笑；土拨鼠从洞里探头咯咯笑；花豹泡在水里；右下角石头上一只小瓢虫 | wide / 好笑 | Marmot: Ha-ha! Just a little jump! | Goat standing on the far bank rock grinning, brown marmot popping out of a burrow giggling, Leopard sitting in the water soaked, wide shot, tiny red ladybug on a rock in the bottom-right corner |

---

## B4 · Too Slippery（太滑了）

**单元 B 地形反杀** ｜ **实测** 18.9s · 36 词 · 19 句 · 最长 3 词 ｜ **句型** `Too slippery!`
**关键词** ice 冰 · slippery 滑的 · wave 挥手　**音效** 冰面摩擦、扑通入水、敲冰咚

### 英文对白稿（配音只用这一块）

```
[0–4s]
Orca: Come here, Seal!
Seal: Too slippery! [flips onto ice]
Orca: I'll get you!

[4–8s]
Orca: I'm coming!
[Orca slides]
Orca: Whoa! Too slippery!
Seal: Ha-ha!

[8–11s]
Seal: Plop! Bye-bye! [slides into hole]
Orca: Huh?
Orca: Wait, wait!

[11–15s]
Orca: Where's Seal?
Seal: Over here! [waves]
Orca: Huh?!

[15–19s]
Penguin: Ha-ha! Too slippery!
Orca: Ouch! My nose!
Penguin: Bye-bye, Orca!
```

### 中文对照（仅家长参考）

```
[0–4s]
虎鲸：过来，海豹！
海豹：太滑啦！[翻上浮冰]
虎鲸：我要抓住你！
[4–8s]
虎鲸：我来了！
[虎鲸打滑]
虎鲸：哇！太滑了！
海豹：哈哈！
[8–11s]
海豹：扑通！拜拜！[滑进冰洞]
虎鲸：咦？
虎鲸：等等，等等！
[11–15s]
虎鲸：海豹呢？
海豹：在这儿呢！[挥手]
虎鲸：什么？！
[15–19s]
企鹅：哈哈！太滑了！
虎鲸：哎哟！我的鼻子！
企鹅：拜拜，虎鲸！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Too slippery! | slippery / cold / wet | 脚底打滑晃两下 → 抱臂发抖 |

**角色块**（每镜复制）：`black-and-white orca with round head and dorsal fin; grey spotted seal with round eyes and whiskers; small black-and-white penguin`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 冰海：虎鲸追海豹，海豹拼命游向一块浮冰 | wide / 紧张 | Orca: Come here, Seal! | icy sea with floating ice, black-and-white orca chasing a grey spotted seal, seal swimming fast toward an ice floe, wide shot |
| S2 | 4–8s | 海豹翻身爬上浮冰；虎鲸冲上来在光滑冰面上打滑，鳍乱挥 | medium / 滑稽 | Orca: I'm coming! | Seal flipping onto a flat ice floe, Orca rushing up and sliding on the smooth ice surface, fins flailing, medium shot |
| S3 | 8–11s | 海豹贴着冰面滑到一个小圆冰洞，扑通钻下去，只溅起一点水花；虎鲸看着 | medium / 机灵 | Seal: Plop! Bye-bye! | Seal sliding across the ice and slipping into a small round hole, tail splashing, Orca watching, medium shot |
| S4 | 11–15s | 虎鲸在冰边冒头左右张望；远处海豹从另一个冰洞探出头挥手 | medium / 懵 | Orca: Where's Seal? | Orca's head popping out of the water near the floe looking around confused, Seal's head peeking out of a hole far behind with a wave, medium shot |
| S5 | 15–19s | 海豹在远处拍水；企鹅在冰上拍手大笑；虎鲸一鼻子磕在冰面上冒出星星；右下角冰面一只小瓢虫 | wide / 好笑 | Penguin: Ha-ha! Too slippery! | Seal waving from the water behind, small penguin clapping on the ice, Orca bonking its nose on the ice floe with stars, wide shot, tiny red ladybug on the ice in the bottom-right corner |

---

## C1 · Wrong Hole（啄错洞了）

**单元 C 意外帮手** ｜ **实测** 18.8s · 37 词 · 16 句 · 最长 3 词 ｜ **句型** `Wrong hole!`
**关键词** hole 洞 · dig 挖 · peck 啄　**音效** 俯冲风声、啄啄啄、挖土沙沙、啵

### 英文对白稿（配音只用这一块）

```
[0–4s]
Eagle: There you are!
Mouse: Oh no! [runs]
Eagle: Stop, Mouse!

[4–8s]
Eagle: Come out, Mouse!
[Peck, peck]
Mouse: No way, Eagle!
Mouse: Go away!

[8–11s]
Mole: Dig, dig, dig!
Mouse: A new hole! Thanks, Mole!
Mole: Hurry, hurry!

[11–15s]
Mouse: Bye-bye, Eagle! [pops out behind]
Eagle: Huh?

[15–19s]
Eagle: Come out now!
Mole: Wrong hole!
Mouse: Wrong hole! Bye!
```

### 中文对照（仅家长参考）

```
[0–4s]
老鹰：找到你了！
老鼠：糟了！[跑]
老鹰：站住，老鼠！
[4–8s]
老鹰：出来，老鼠！
[啄，啄]
老鼠：想得美，老鹰！
老鼠：走开！
[8–11s]
鼹鼠：挖，挖，挖！
老鼠：新洞口！谢谢鼹鼠！
鼹鼠：快，快！
[11–15s]
老鼠：拜拜，老鹰！[从背后钻出来]
老鹰：咦？
[15–19s]
老鹰：快出来！
鼹鼠：啄错洞啦！
老鼠：啄错洞啦！拜拜！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Wrong hole! | hole / way / door | 指着洞说 wrong，再摊手摇头 |

**角色块**（每镜复制）：`brown eagle with white head and yellow beak; tiny grey mouse with big round ears and pink nose; small brown mole with big pink nose and tiny eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 草地：老鹰张开大翅膀从天空俯冲下来，小鼠贴着草地拼命跑 | wide / 惊险 | Eagle: There you are! | meadow, brown eagle diving from the sky with wings spread at a tiny grey mouse running across the grass, wide shot |
| S2 | 4–8s | 小鼠一头钻进草坡上的小洞；老鹰落在洞口猛啄，羽毛乱抖 | medium / 凶狠 | Eagle: Come out, Mouse! | Mouse diving into a small hole in a grassy mound, Eagle landing and pecking at the hole, feathers ruffled, medium shot |
| S3 | 8–11s | 地下剖面：鼹鼠抡着小爪子飞快挖土，身后一条新地道延伸向老鹰背后 | close-up / 忙碌 | Mole: Dig, dig, dig! | cross-section view underground, small brown mole with big pink nose digging fast through soil, a tunnel extending behind him, close-up |
| S4 | 11–15s | 老鹰背后地面冒出第二个洞口，小鼠探出头踮脚溜走，还回头挥挥手；老鹰仍埋头啄第一个洞 | medium / 悄悄 | Mouse: Bye-bye, Eagle! | second hole opening right behind Eagle's back, Mouse popping out and tiptoeing away waving, Eagle still pecking the first hole, medium shot |
| S5 | 15–19s | 鼹鼠从新洞探出头咧嘴笑，老鹰愣愣回头、羽毛炸起；右下角蘑菇上一只小瓢虫 | wide / 喜感 | Eagle: Come out now! | Mole popping out of the new hole grinning, Eagle turning around with feathers on end, wide shot, tiny red ladybug on a mushroom in the bottom-right corner |

---

## C2 · Mama's Headbutt（妈妈的铁头功）

**单元 C 意外帮手** ｜ **实测** 17.1s · 32 词 · 19 句 · 最长 3 词 ｜ **句型** `Mama's here!`
**关键词** hide 躲 · bonk 砰 · lamb 小羊　**音效** 汪汪、嗅嗅、卡通闷响“砰”、小羊咩

### 英文对白稿（配音只用这一块）

```
[0–3s]
Dog: Woof, woof! Come here!
Lamb: No, no! Mama!
Lamb: Help!

[3–7s]
Lamb: Mama, help!
Mama Sheep: Mama's here!
Lamb: Phew!

[7–10s]
Dog: Grrr... I'll get you!
Mama Sheep: Try it, Dog.
Dog: Grrr!

[10–14s]
Mama Sheep: BONK!
Dog: Ouch! Ow, ow!
[Dog flies back]

[14–17s]
Lamb: Mama's here! Baa!
Dog: Dizzy...
Mama Sheep: Bye-bye, Dog!
```

### 中文对照（仅家长参考）

```
[0–3s]
狗：汪汪！过来！
小羊：不要，不要！妈妈！
小羊：救命！
[3–7s]
小羊：妈妈，救命！
羊妈妈：妈妈在这儿！
小羊：呼——
[7–10s]
狗：呜……我要抓住你！
羊妈妈：试试看，狗。
狗：呜——
[10–14s]
羊妈妈：砰！
狗：哎哟！噢，噢！
[狗被顶飞]
[14–17s]
小羊：妈妈在这儿！咩！
狗：晕乎乎……
羊妈妈：拜拜，狗！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Mama's here! | here / home / safe | 躲到家长身后探头 → 家长低头“顶”一下 |

**角色块**（每镜复制）：`shaggy brown farm dog with red collar; small white woolly lamb with pink ears; big white sheep with curly wool and gentle face`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 草地：棕色大狗追白色小羊，小羊朝一只大白羊跑去 | wide / 慌张 | Dog: Woof, woof! Come here! | green pasture, shaggy brown farm dog chasing a small woolly lamb, lamb running toward a big white sheep, wide shot |
| S2 | 3–7s | 小羊躲到羊妈妈毛茸茸的腿后探头；羊妈妈转过身，神色平静但认真 | medium / 安心 | Lamb: Mama, help! | Lamb hiding behind Mama Sheep's woolly legs peeking, Mama Sheep turning with a calm frown, medium shot |
| S3 | 7–10s | 大狗压低鼻子慢慢靠近，龇牙低吼，尾巴竖起 | medium / 凶 | Dog: Grrr... I'll get you! | Dog creeping closer with nose low sniffing, teeth showing a little, tail up, medium shot |
| S4 | 10–14s | 羊妈妈低下头，一角顶过去“砰”！大狗四脚离地往后飞去，画着弧线 | medium / 干脆 | Mama Sheep: BONK! | Mama Sheep lowering her head and butting Dog with a BONK, Dog flying backward through the air, sound effect lines, medium shot |
| S5 | 14–17s | 大狗坐在草地上蚊香眼直晃；小羊从羊妈妈身后探出头笑；右下角野花上一只小瓢虫 | wide / 解气 | Lamb: Mama's here! Baa! | Dog sitting on the grass dizzy with spiral eyes, Lamb peeking from behind Mama Sheep smiling, wide shot, tiny red ladybug on a flower in the bottom-right corner |

---

## C3 · Turtle Ferry（乌龟渡船）

**单元 C 意外帮手** ｜ **实测** 18.2s · 36 词 · 15 句 · 最长 4 词 ｜ **句型** `Hold on tight!`
**关键词** hold 抓紧 · dive 潜水 / 下潜 · turtle 乌龟　**音效** 嘶嘶、咕噜气泡、哗啦出水

### 英文对白稿（配音只用这一块）

```
[0–4s]
Snake: Hop, hop, little Frog!
Frog: Hiss, hiss, slow Snake!

[4–7s]
Frog: Turtle, help!
Turtle: Hop on! Hold on tight!

[7–11s]
Snake: Where did you go?
Turtle: Glub, glub, glub... [dives]

[11–14s]
Snake: Huh? Gone?
[Lotus leaf lands on Snake]
Snake: Ugh! My head!

[14–18s]
Turtle: Here we are!
Frog: Hold on tight! Bye-bye!
Snake: Bye...
```

### 中文对照（仅家长参考）

```
[0–4s]
蛇：跳呀跳，小青蛙！
青蛙：嘶嘶，慢蛇！
[4–7s]
青蛙：乌龟，救命！
乌龟：上来！抓稳了！
[7–11s]
蛇：你去哪儿了？
乌龟：咕噜，咕噜，咕噜……[下潜]
[11–14s]
蛇：咦？不见了？
[一片荷叶扣在蛇头上]
蛇：呃！我的头！
[14–18s]
乌龟：到啦！
青蛙：抓稳了！拜拜！
蛇：拜……
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Hold on tight! | tight / on / fast | 抱紧自己的胳膊，左右晃两下 |

**角色块**（每镜复制）：`long green snake with yellow belly; small bright green frog, big round eyes; green turtle with round patterned shell`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 荷塘边：绿蛇吐着信子飞快滑行追青蛙，青蛙沿塘边连跳 | wide / 紧张 | Snake: Hop, hop, little Frog! | lotus pond, long green snake slithering fast after a small green frog hopping along the bank, snake tongue out, wide shot |
| S2 | 4–7s | 青蛙跳上塘边乌龟的背，乌龟笑着；四周是荷叶 | medium / 灵机 | Frog: Turtle, help! | Frog hopping onto the back of a green turtle beside the pond, turtle smiling, lily pads around, medium shot |
| S3 | 7–11s | 乌龟驮着青蛙一头沉入水下，水面冒出一串气泡；蛇的头在水面上方张望 | medium / 下潜 | Snake: Where did you go? | Turtle diving underwater with Frog on its shell, bubbles rising, snake's head above water looking down, medium shot |
| S4 | 11–14s | 蛇在荷叶间左看右看找不到，一片荷叶正好扣在它头上 | medium / 疑惑 | Snake: Huh? Gone? | Snake looking left and right confused among lotus leaves, a lotus leaf landing on his head, medium shot |
| S5 | 14–18s | 远处池塘另一边乌龟浮出水面，青蛙骑在背上挥手；蛇被荷叶缠住；右下角荷花上一只小瓢虫 | wide / 开心 | Turtle: Here we are! | Turtle surfacing far across the pond with Frog waving from its back, Snake tangled in lotus leaves, wide shot, tiny red ladybug on a lotus flower in the bottom-right corner |

---

## C4 · Cool Off（凉快凉快）

**单元 C 意外帮手** ｜ **实测** 17.7s · 34 词 · 17 句 · 最长 3 词 ｜ **句型** `Cool off!`
**关键词** trunk 象鼻 · spray 喷水 · cool 凉快　**音效** 虎啸、象鼻喷水哗啦、滴水

### 英文对白稿（配音只用这一块）

```
[0–4s]
Tiger: Growl! Run, Deer!
Deer: Help, help!

[4–7s]
Deer: Elephant, hide me!
Elephant: Shhh! Stay here.

[7–11s]
Tiger: There you are!
Elephant: Cool off, Tiger! [spray]

[11–14s]
Tiger: Cool off? Brrr!
Elephant: Ha-ha!
Tiger: Too cold! Bye!

[14–18s]
Deer: Cool off, Tiger!
Elephant: Ha-ha! Splash!
Deer: Thank you, Elephant!
```

### 中文对照（仅家长参考）

```
[0–4s]
老虎：嗷呜！跑，小鹿！
小鹿：救命，救命！
[4–7s]
小鹿：大象，帮我藏起来！
大象：嘘！待在这儿。
[7–11s]
老虎：找到你了！
大象：凉快凉快，老虎！[喷水]
[11–14s]
老虎：凉快？好冷！
大象：哈哈！
老虎：太冷了！拜拜！
[14–18s]
小鹿：凉快凉快，老虎！
大象：哈哈！哗啦！
小鹿：谢谢你，大象！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Cool off! | cool / splash / wet | 假装甩水花 → 抱臂发抖说 brrr |

**角色块**（每镜复制）：`orange tiger with black stripes and white muzzle; small light-brown fawn with white spots and big ears; grey elephant with big ears and long trunk`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 丛林水塘边：老虎张牙舞爪追一只小梅花鹿，小鹿朝水塘方向跑 | wide / 紧张 | Tiger: Growl! Run, Deer! | jungle pond, orange tiger chasing a small light-brown spotted fawn, tiger growling, deer running toward the water, wide shot |
| S2 | 4–7s | 小鹿一头躲到浅水里的大象身后，大象眨眨眼 | medium / 机灵 | Deer: Elephant, hide me! | Deer hiding behind a grey elephant standing in the shallow pond, Elephant winking, medium shot |
| S3 | 7–11s | 老虎凑近，大象把长鼻子吸满水慢慢抬起；小鹿在象腿后偷看 | medium / 蓄力 | Tiger: There you are! | Tiger creeping closer, Elephant lifting its long trunk full of water, Deer peeking, medium shot |
| S4 | 11–14s | 大象鼻子一甩喷出水柱直冲老虎；老虎浑身滴水，一脸懵，抱臂发抖 | medium / 懵 | Tiger: Cool off? Brrr! | Elephant spraying a big jet of water from its trunk onto Tiger, Tiger soaked and dripping, medium shot |
| S5 | 14–18s | 小鹿从大象腿边探头笑；大象咧嘴笑；远处老虎湿淋淋一路滴水跑远；右下角叶上一只小瓢虫 | wide / 好笑 | Deer: Cool off, Tiger! | Deer peeking from behind Elephant smiling, Elephant grinning, Tiger running off dripping wet with a puddle trail, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## 附录 A · 12 集校验总表（`count_words.py --dialogue` 实测）

| 编号 | 英文标题 | 词数 | 句数 | 预计秒 | 最长句 | 结果 |
|---|---|---|---|---|---|---|
| A1 | The Bell Trick | 36 | 15 | 18.2 | 3 词 | ✅ 15–20s |
| A2 | Honey Trap | 32 | 14 | 16.3 | 4 词 | ✅ 15–20s |
| A3 | Banana Break | 34 | 19 | 18.0 | 3 词 | ✅ 15–20s |
| A4 | The Loudest Roar | 33 | 17 | 17.2 | 3 词 | ✅ 15–20s |
| B1 | Muddy Pig, Where? | 38 | 20 | 19.9 | 4 词 | ✅ 15–20s |
| B2 | Fox Goes Swimming | 35 | 18 | 18.3 | 3 词 | ✅ 15–20s |
| B3 | Tiny Rocks | 35 | 13 | 17.5 | 4 词 | ✅ 15–20s |
| B4 | Too Slippery | 36 | 19 | 18.9 | 3 词 | ✅ 15–20s |
| C1 | Wrong Hole | 37 | 16 | 18.8 | 3 词 | ✅ 15–20s |
| C2 | Mama's Headbutt | 32 | 19 | 17.1 | 3 词 | ✅ 15–20s |
| C3 | Turtle Ferry | 36 | 15 | 18.2 | 4 词 | ✅ 15–20s |
| C4 | Cool Off | 34 | 17 | 17.7 | 3 词 | ✅ 15–20s |

> 全部满足：15–20s、无超 7 词句子；每集只有 1 个复现句型且出现 2–3 次；每集 ≥3 个动物角色以对白互动；结尾均为小动物逃脱、追捕者吃瘪。角色名（`Cat:`/`Mama Sheep:` 等）与方括号 `[舞台提示]` 不计入词数。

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

- 配音：按角色分配不同音色方言（至少追捕者 / 逃跑者 / 第三人 3 种音色），方括号舞台提示不念
- 配图：按上面 5 镜提示词逐镜生图（flat-vector 可直接用）
- 剪映草稿：复用 story-studio 的 `render-history-video`（1080×1920、30fps、默认不上字幕）
- 安全口径：追逐均为卡通喜剧，不出现咬伤、血腥、捕食画面
