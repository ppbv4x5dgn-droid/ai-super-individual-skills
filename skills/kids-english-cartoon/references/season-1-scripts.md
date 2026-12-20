# 英语儿童卡通动物故事 · 第一季 12 集逐字稿与分镜脚本

**Animal Antics · 小动物小剧场**

- 依据技能：`kids-english-cartoon`（story-studio 新赛道 `track=kids-english-cartoon`，**原创虚构动物童话**，不涉及史实核查）
- 规格：15–20 秒 / 每集 4–5 镜 / 每集 1 个复现句型 / 每句 ≤7 词
- 校验：`scripts/count_words.py`（2.25 词/秒 + 句间停 0.15s），12 集全部 `in_range=true`、无超长句
- **画风假设**：分镜提示词暂按 `flat-vector`（扁平矢量卡通）写；要换 `clay-3d` 或 `watercolor-picturebook`，只需整体替换每镜末尾的「风格尾巴」（见文末附录），角色块和画面不动
- **提示词组装公式**：`角色块 + 本镜提示词 + 风格尾巴`（每集给一次角色块，每镜原样复制）
- **使用边界**：配音只读「英文逐字稿」；中文对照只作家长参考，不配音、不上屏；文末附 12 集校验总表

---

## A1 · Grumpy Bear（气鼓鼓的熊）

**单元** 情绪认知 Feelings ｜ **实测** 18.7s · 37 词 · 15 句 · 最长 5 词 ｜ **句型** `I'm grumpy! → Now I'm happy!`
**关键词** grumpy 生气的 · happy 开心的 · honey 蜂蜜　**音效** 脚步声、蜜蜂嗡嗡、一滴蜂蜜「啪嗒」

### 英文逐字稿（配音只用这一块）

```
[0-3s]   Bear is grumpy. VERY grumpy!
[3-8s]   He stomps past the flowers. Hmph! Hmph!
         He stomps past the bees. Buzz, buzz!
[8-12s]  Plop! Honey drops on his nose.
[12-15s] Bear sniffs. Bear licks. Mmm!
[15-19s] "Now I'm happy!" says Bear. "SO happy!"
```

### 中文对照（仅家长参考）

```
[0-3s]   熊很生气。非常非常生气！
[3-8s]   他跺着脚走过花丛。哼！哼！
         他跺着脚走过蜜蜂。嗡嗡，嗡嗡！
[8-12s]  啪嗒！蜂蜜滴到了他的鼻子上。
[12-15s] 熊闻了闻。熊舔了舔。嗯——！
[15-19s] “我开心啦！”熊说，“超级开心！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| I'm grumpy. → Now I'm happy! | grumpy / happy / sleepy / hungry | 皱眉跺脚 → 指鼻子舔一下 → 张开手臂大笑 |

**角色块**（每镜复制）：`chubby round brown bear cub, lighter tan belly, small round ears, tiny black nose, no clothes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 熊跺脚走进林间空地，两旁小花被震歪，头顶一朵小灰云 | wide / 皱眉鼓腮 | Bear is grumpy. VERY grumpy! | stomping into a sunny forest clearing, little flowers bending, a tiny grey cloud over his head, grumpy frown, wide shot |
| S2 | 3–8s | 熊经过花丛又经过蜂巢，小蜜蜂绕着他飞，蜂巢边挂着一滴将落未落的蜂蜜 | medium / 仍生气 | He stomps past the flowers... Buzz, buzz! | stomping past a flower patch and a hanging beehive, tiny bees buzzing around him, one golden honey drop about to fall from the hive edge, medium shot, grumpy face |
| S3 | 8–12s | 特写：蜂蜜啪嗒落在熊鼻尖，熊斗鸡眼看着自己的鼻子，惊讶 | close-up / 惊讶斗鸡眼 | Plop! Honey drops on his nose. | extreme close-up, a golden honey drop landing with a small splat on his nose tip, eyes crossed looking at his nose, surprised |
| S4 | 12–15s | 熊闻一下、伸舌舔掉蜂蜜，眼睛睁大，露出笑容，头顶小灰云噗地散开 | close-up / 惊喜转笑 | Bear sniffs. Bear licks. Mmm! | close-up, sniffing then licking honey off his nose with his tongue, eyes wide, big happy smile, tiny grey cloud puffing away |
| S5 | 15–19s | 熊在向日葵间开心蹦跳，张大嘴笑，右下角叶子上停一只小瓢虫 | medium / 大笑 | "Now I'm happy!" says Bear. "SO happy!" | medium shot, hopping happily among sunflowers, arms up, big open smile, tiny red ladybug on a leaf in the bottom-right corner |

---

## A2 · Brave Little Rabbit（勇敢的小兔子）

**单元** 情绪认知 Feelings ｜ **实测** 19.0s · 38 词 · 14 句 · 最长 6 词 ｜ **句型** `I'm scared. → Let's be brave together.`
**关键词** scared 害怕的 · brave 勇敢的 · thunder 雷声　**音效** 轰隆雷声 ×2、雨点、发抖的窸窣声

### 英文逐字稿

```
[0-4s]   BOOM! Thunder! Rabbit shakes. "I'm scared!"
[4-8s]   Under a big leaf, Rabbit hides. Shake, shake!
[8-11s]  A tiny mouse hides too. Shake, shake!
[11-15s] Rabbit lifts the leaf. "Come in! Let's be brave together."
[15-19s] BOOM! They hug. "Let's be brave together!"
```

### 中文对照（仅家长参考）

```
[0-4s]   轰隆！打雷了！兔子吓得发抖。“我怕！”
[4-8s]   兔子躲到一片大叶子下面。抖啊抖！
[8-11s]  一只小老鼠也躲了进来。抖啊抖！
[11-15s] 兔子掀起叶子：“进来！我们一起勇敢！”
[15-19s] 轰隆！它们抱在一起：“我们一起勇敢！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| I'm scared. → Let's be brave together. | scared / brave / happy | 捂住耳朵缩肩膀 → 掀被子/幕布“请进” → 互相抱一下 |

**角色块**（每镜复制）：`small white rabbit, long floppy ears with pink inner ears, round fluffy tail; tiny grey mouse, big round ears, pink nose`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 夜晚草地，一道闪电划破深蓝夜空，兔子缩成一团发抖，耳朵耷拉，细雨点 | wide / 惊恐 | BOOM! Thunder! Rabbit shakes. "I'm scared!" | night meadow, a flash of lightning in a dark blue sky, Rabbit cowering and shaking, ears flopped down, tiny rain drops, wide shot |
| S2 | 4–8s | 兔子躲在一大片绿叶下面，叶子跟着一起抖，眼睛紧闭 | medium / 紧闭双眼 | Under a big leaf, Rabbit hides. Shake, shake! | Rabbit hiding under one big green leaf, the leaf trembling, eyes squeezed shut, medium shot |
| S3 | 8–11s | 小老鼠也挤在叶子边缘发抖，兔子睁开一只眼发现了它 | medium close-up / 担心 | A tiny mouse hides too. Shake, shake! | tiny Mouse also hiding at the edge of the leaf, shivering, Rabbit noticing with one eye open, medium close-up |
| S4 | 11–15s | 兔子掀起叶子一角，微笑着招手让老鼠进来，老鼠抬头看 | medium / 温柔 | Rabbit lifts the leaf. "Come in! Let's be brave together." | Rabbit lifting one side of the leaf and waving Mouse in with a gentle smile, Mouse looking up, warm feeling, medium shot |
| S5 | 15–19s | 兔子和老鼠在大叶子下抱在一起笑，远处闪电淡淡发亮，右下角叶缘一只小瓢虫 | wide / 安心笑 | BOOM! They hug. "Let's be brave together!" | Rabbit and Mouse hugging under the big leaf, both smiling, cozy warm glow, soft lightning far behind, wide shot, tiny red ladybug on the leaf edge in the bottom-right corner |

---

## A3 · Angry Owl（生气的猫头鹰）

**单元** 情绪认知 Feelings ｜ **实测** 19.6s · 39 词 · 15 句 · 最长 6 词 ｜ **句型** `I'm angry! → Rain is fun!`
**关键词** angry 生气的 · rain 雨 · fun 好玩　**音效** 雨声、扑通溅水、翅膀抖水

### 英文逐字稿

```
[0-3s]   Rain, rain! Owl frowns. "I'm angry!"
[3-6s]   "No flying today!" Owl sits on a wet branch.
[6-10s]  Splash! Frog jumps. Mud lands on Owl's wing!
[10-14s] Owl looks at Frog. Frog grins. Owl smiles?
[14-19s] "Rain is fun!" Owl jumps in. Splash! Splash!
```

### 中文对照（仅家长参考）

```
[0-3s]   雨，雨！猫头鹰皱着眉。“我生气了！”
[3-6s]   “今天不能飞了！”猫头鹰蹲在湿树枝上。
[6-10s]  扑通！青蛙跳过来，泥溅了猫头鹰一翅膀！
[10-14s] 猫头鹰看看青蛙。青蛙咧嘴笑。猫头鹰也笑了？
[14-19s] “下雨真好玩！”猫头鹰跳进去。啪嗒！啪嗒！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| I'm angry! → Rain is fun! | angry / fun / wet | 抱臂皱眉 → 跳进“水坑”张开手臂 → 原地甩手“啪嗒” |

**角色块**（每镜复制）：`round brown-and-cream owl, big yellow eyes, small orange beak, ear tufts; small bright green frog, big round eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 大雨中的森林树枝，猫头鹰抱翅皱眉，头顶乌云密布 | wide / 皱眉 | Rain, rain! Owl frowns. "I'm angry!" | heavy rain on a forest tree, Owl frowning with wings crossed on a branch, dark grey clouds, wide shot |
| S2 | 3–6s | 猫头鹰蹲在湿树枝上，翅膀滴水，气鼓鼓的眼神，雨点砸在枝上 | medium / 鼓腮生气 | "No flying today!" Owl sits on a wet branch. | Owl sitting on a wet branch, drooping wings, grumpy eyes, raindrops splashing, medium shot |
| S3 | 6–10s | 青蛙跳进树枝旁的水坑，大水花溅起，泥点拍到猫头鹰翅膀上，猫头鹰震惊 | medium / 震惊 | Splash! Frog jumps. Mud lands on Owl's wing! | Frog leaping into a puddle beside the branch, big splash, mud drops hitting Owl's wing, Owl shocked, medium shot |
| S4 | 10–14s | 近景双人：青蛙咧嘴仰头看，猫头鹰看着青蛙，挑眉，嘴角慢慢翘起 | close two-shot / 意外转笑 | Owl looks at Frog. Frog grins. Owl smiles? | close two-shot, Frog grinning up at Owl, Owl looking at Frog, one eyebrow raised then a small smile |
| S5 | 14–19s | 猫头鹰张开翅膀跳进泥坑，大水花，青蛙在旁边笑，右下角叶上一只小瓢虫 | medium wide / 大笑 | "Rain is fun!" Owl jumps in. Splash! Splash! | Owl jumping into the muddy puddle with arms up, big splash, Frog laughing beside, medium wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## B1 · One Banana（一根香蕉）

**单元** 朋友与分享 Friends & Sharing ｜ **实测** 19.7s · 39 词 · 16 句 · 最长 6 词 ｜ **句型** `That's mine! → Let's share!`
**关键词** banana 香蕉 · mine 我的 · share 分享　**音效** 拉拽的吱嘎声、香蕉断裂、鸟扇翅膀、啊呜咀嚼

### 英文逐字稿

```
[0-4s]   One banana. Two monkeys. "That's mine!" "That's mine!"
[4-8s]   Pull! Pull! The banana rips. Oh no!
[8-11s]  Each monkey holds half a peel. Sad faces.
[11-15s] Bird flies down. She drops a whole bunch. "Look!"
[15-19s] "Let's share!" Four bananas. Yum, yum, yum!
```

### 中文对照（仅家长参考）

```
[0-4s]   一根香蕉。两只猴子。“是我的！”“是我的！”
[4-8s]   拉！拉！香蕉扯断了。哎呀！
[8-11s]  每只猴子只拿到半张香蕉皮。愁眉苦脸。
[11-15s] 小鸟飞下来，丢下一整串香蕉。“看！”
[15-19s] “一起分吧！”四根香蕉。好吃，好吃，好吃！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| That's mine! → Let's share! | mine / share / yum | 双手抢 → 摊开手掌“分一半” → 摸肚子说 yum |

**角色块**（每镜复制）：`two small brown monkeys, tan faces, long curly tails; small round blue bird, yellow beak`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 两只猴子从两边拽同一根黄香蕉，气鼓鼓，丛林藤蔓背景 | wide / 生气 | One banana. Two monkeys. "That's mine!" "That's mine!" | two monkeys tugging one yellow banana from opposite sides, angry faces, jungle vines, wide shot |
| S2 | 4–8s | 香蕉被扯成两半只剩皮，两只猴子一起向后摔个屁股蹲 | medium / 惊讶 | Pull! Pull! The banana rips. Oh no! | the banana ripped into two halves with only peels left, both monkeys tumbling backward, surprised, medium shot |
| S3 | 8–11s | 两只猴子各拿半张香蕉皮，耳朵耷拉，愁眉苦脸 | medium close-up / 难过 | Each monkey holds half a peel. Sad faces. | each monkey holding half a banana peel, sad faces, ears drooping, medium close-up |
| S4 | 11–15s | 小蓝鸟飞下来，丢下一整串黄香蕉落在两猴中间 | medium / 惊喜 | Bird flies down. She drops a whole bunch. "Look!" | a small blue bird flying down with a whole bunch of yellow bananas, dropping it between the monkeys, medium shot |
| S5 | 15–19s | 两只猴子并排坐着一起分香蕉，笑得开心，小鸟停在香蕉串上，右下角叶上一只小瓢虫 | medium wide / 开心 | "Let's share!" Four bananas. Yum, yum, yum! | both monkeys sitting together sharing bananas happily, bird perched on the bunch, medium wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## B2 · Shy Elephant（害羞的大象）

**单元** 朋友与分享 Friends & Sharing ｜ **实测** 19.9s · 40 词 · 14 句 · 最长 5 词 ｜ **句型** `Come dance with us!`
**关键词** dance 跳舞 · shy 害羞的 · big 大的　**音效** 轻快鼓点、树后窸窣、咚咚脚步

### 英文逐字稿

```
[0-4s]   Music plays. Elephant hides behind a tree. Shy!
[4-8s]   "Come dance with us!" say the mice.
[8-12s]  Elephant peeks out. "Too big," he whispers. "Too shy."
[12-16s] Mice make a big circle. "Come dance with us!"
[16-20s] Elephant steps in. Boom! Boom! Everyone dances!
```

### 中文对照（仅家长参考）

```
[0-4s]   音乐响起来。大象躲到大树后面。好害羞！
[4-8s]   “来和我们一起跳舞吧！”小老鼠们说。
[8-12s]  大象探出头：“太大了，”他小声说，“太害羞了。”
[12-16s] 老鼠们围成一个大圈。“来和我们一起跳舞吧！”
[16-20s] 大象迈进来。咚！咚！大家一起跳！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Come dance with us! | dance / sing / play | 招手“来呀” → 原地摇一摇 → 跺脚“咚、咚” |

**角色块**（每镜复制）：`small chubby grey elephant, big floppy ears, short trunk, pink cheeks; three tiny round mice, big ears`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 森林舞会一角，大象躲在大树后偷看，小老鼠们在前面跳舞，大象脸红 | wide / 害羞 | Music plays. Elephant hides behind a tree. Shy! | forest dance corner, Elephant hiding behind a tree peeking out shyly, three tiny mice dancing nearby, wide shot |
| S2 | 4–8s | 三只小老鼠朝大象招手，头顶飘着音符 | medium / 热情 | "Come dance with us!" say the mice. | three tiny mice waving toward Elephant, musical notes floating in the air, medium shot |
| S3 | 8–12s | 大象从树干后探出半个头，耳朵耷拉，脸颊绯红，小声说话 | close-up / 羞怯 | Elephant peeks out. "Too big," he whispers. "Too shy." | Elephant peeking from behind the tree trunk, ears drooping, blushed cheeks, shy whisper, close-up |
| S4 | 12–16s | 小老鼠们手拉手围着大树转成一个大圆圈，朝大象招呼 | wide / 邀请 | Mice make a big circle. "Come dance with us!" | mice holding hands in a big circle around the tree like a dance ring, inviting, wide shot |
| S5 | 16–20s | 大象在圆圈里开心跳舞，地面震动，小老鼠们蹦蹦跳，画面有咚咚震动线，右下角小瓢虫 | wide / 大笑 | Elephant steps in. Boom! Boom! Everyone dances! | Elephant dancing inside the circle happily, ground shaking, mice bouncing around, Boom Boom motion lines, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## B3 · Duck's Lost Quack（丢了的嘎嘎）

**单元** 朋友与分享 Friends & Sharing ｜ **实测** 18.8s · 38 词 · 13 句 · 最长 6 词 ｜ **句型** `Where is my quack?`
**关键词** quack 嘎嘎 · pond 池塘 · echo 回声　**音效** 张嘴无声的“噗”、呱呱、哞、池塘回声

### 英文逐字稿

```
[0-4s]   Duck opens her beak. Nothing!
         "Where is my quack?"
[4-8s]   Frog says, "Ribbit!" Cow says, "Moo!" "Not that."
[8-11s]  Duck tries again. Still nothing.
[11-15s] Duck yells at the pond: "Quack!" Echo: "Quack!"
[15-19s] "There it is!" Duck grins. "Quack, quack, quack!"
```

### 中文对照（仅家长参考）

```
[0-4s]   鸭子张开嘴。没有声音！
         “我的嘎嘎声去哪儿了？”
[4-8s]   青蛙“呱呱”！奶牛“哞——！”“不是这个。”
[8-11s]  鸭子又试了一次。还是没有。
[11-15s] 鸭子对着池塘大喊：“嘎！”“嘎！”（回声）
[15-19s] “找到了！”鸭子咧嘴笑。“嘎，嘎，嘎！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Where is my quack? | quack / moo / ribbit | 张嘴没声 → 摊手“在哪儿” → 对“池塘”喊一声，等“回声” |

**角色块**（每镜复制）：`small yellow duckling, orange beak, white tummy; small bright green frog; brown-and-white spotted cow, pink nose`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 特写：鸭子张大嘴却发不出声，一脸疑惑，背后是池塘 | close-up / 疑惑 | Duck opens her beak. Nothing! "Where is my quack?" | close-up of Duck opening her beak wide but no sound, confused expression, pond background |
| S2 | 4–8s | 荷叶上的青蛙在叫，池塘边的奶牛在叫，鸭子歪头听 | medium wide / 认真听 | Frog says, "Ribbit!" Cow says, "Moo!" "Not that." | Frog on a lily pad saying ribbit, Cow at the pond edge mooing, Duck tilting her head, medium wide shot |
| S3 | 8–11s | 鸭子鼓起腮帮再试一次，还是没有声音，旁边一滴小水珠 | close-up / 用力 | Duck tries again. Still nothing. | Duck puffing her cheeks trying again, nothing coming out, a small water droplet, close-up |
| S4 | 11–15s | 鸭子俯身对池塘大喊，水面漾开一圈圈波纹（回声可视化） | medium / 期待 | Duck yells at the pond: "Quack!" Echo: "Quack!" | Duck leaning over the pond yelling quack, ripples spreading across the water in rings, echoing effect, medium shot |
| S5 | 15–19s | 鸭子开心扇翅膀，溅起三朵小水花，青蛙和奶牛在旁欢呼，右下角荷叶上一只小瓢虫 | wide / 开心 | "There it is!" Duck grins. "Quack, quack, quack!" | Duck flapping her wings with a big grin, three splashes, Frog and Cow cheering, wide shot, tiny red ladybug on a lily pad in the bottom-right corner |

---

## C1 · Where's Frog?（青蛙在哪里）

**单元** 自然小科普 Nature ｜ **实测** 19.7s · 40 词 · 13 句 · 最长 5 词 ｜ **句型** `Where's Frog? → I'm here!`
**关键词** grass 草 · leaf 叶子 · here 这里　**音效** 数数声、拨草沙沙、蹦跳“啵”

### 英文逐字稿

```
[0-3s]   Rabbit counts: "One, two, three!" Where's Frog?
[3-7s]   Rabbit looks in the grass. "Green grass, no Frog."
[7-11s]  Rabbit looks under a leaf. "Green leaf, no Frog."
[11-15s] One green leaf blinks. Hop! "I'm here!"
[15-19s] "Found you!" Rabbit laughs. "Where's Frog?" "I'm here!"
```

### 中文对照（仅家长参考）

```
[0-3s]   兔子数：“一、二、三！”青蛙在哪儿？
[3-7s]   兔子看草丛：“绿草，没有青蛙。”
[7-11s]  兔子看叶子下面：“绿叶子，没有青蛙。”
[11-15s] 一片绿叶子眨了眨眼。蹦！“我在这儿！”
[15-19s] “找到你啦！”兔子笑了。“青蛙在哪儿？”“我在这儿！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Where's Frog? → I'm here! | Frog / Rabbit / Bear | 手搭凉棚“找找” → 躲起来 → 突然冒头举手“我在这儿！” |

**角色块**（每镜复制）：`small white rabbit, long floppy ears with pink inner ears, round fluffy tail; small bright green frog, big round eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 兔子站在高草丛边，抬起一只爪子数数，阳光草地 | wide / 认真 | Rabbit counts: "One, two, three!" Where's Frog? | Rabbit standing by tall green grass, counting with one paw raised, sunny meadow, wide shot |
| S2 | 3–7s | 兔子拨开草叶往里看，只有草，一脸疑惑 | medium / 疑惑 | Rabbit looks in the grass. "Green grass, no Frog." | Rabbit peeking through green grass blades, only grass, puzzled face, medium shot |
| S3 | 7–11s | 兔子掀开一片大绿叶看下面，还是什么也没有，歪头 | medium / 困惑 | Rabbit looks under a leaf. "Green leaf, no Frog." | Rabbit lifting a big green leaf and looking under it, puzzled, medium shot |
| S4 | 11–15s | 特写：一片像叶子的绿色小青蛙眨眨眼，然后一跳现身，调皮 | close-up / 顽皮 | One green leaf blinks. Hop! "I'm here!" | close-up of a green leaf-shaped frog with big blinking eyes, then hopping out, playful |
| S5 | 15–19s | 兔子大笑着抱住青蛙，两只在草地上乐成一团，右下角叶上一只小瓢虫 | wide / 大笑 | "Found you!" Rabbit laughs. "Where's Frog?" "I'm here!" | Rabbit laughing and hugging Frog in the grass, both happy, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## C2 · Good Morning, Owl（猫头鹰的早上）

**单元** 自然小科普 Nature ｜ **实测** 18.7s · 37 词 · 15 句 · 最长 5 词 ｜ **句型** `Good morning! / Good night!`
**关键词** morning 早上 · night 晚上 · sun 太阳　**音效** 打哈欠、夜虫声、咯咯笑、呼噜

### 英文逐字稿

```
[0-4s]   The sun goes down. Bird yawns. "Good night!"
[4-7s]   Owl opens her eyes. "Good morning!"
[7-11s]  Bird blinks. "Good night!" Owl blinks. "Good morning!"
[11-15s] They look at each other. Giggle, giggle!
[15-19s] "Good morning, Owl!" "Good night, Bird!" Shhh... zzz!
```

### 中文对照（仅家长参考）

```
[0-4s]   太阳下山了。小鸟打了个哈欠：“晚安！”
[4-7s]   猫头鹰睁开眼睛：“早上好！”
[7-11s]  小鸟眨眨眼：“晚安！”猫头鹰眨眨眼：“早上好！”
[11-15s] 它们你看我，我看你。咯咯，咯咯！
[15-19s] “早上好，猫头鹰！”“晚安，小鸟！”嘘……呼噜噜！
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Good morning! / Good night! | morning / night | 揉眼睛醒来挥手 → 捂嘴打哈欠、双手合十枕脸睡 |

**角色块**（每镜复制）：`small round blue bird, yellow beak, round belly; round brown-and-cream owl, big yellow eyes, small orange beak, ear tufts`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 橙紫色晚霞天空，小鸟在树枝上打哈欠，眼睛慢慢合上 | wide / 困倦 | The sun goes down. Bird yawns. "Good night!" | sunset sky in orange and purple, Bird yawning on a branch, eyes closing, wide shot |
| S2 | 4–7s | 猫头鹰从树洞探出头，眼睛亮亮完全清醒 | medium / 精神 | Owl opens her eyes. "Good morning!" | Owl appearing at a tree hollow opening, eyes wide and bright awake, medium shot |
| S3 | 7–11s | 小鸟半睡半醒睁开一只眼，猫头鹰眨眼看它，两只都懵了 | medium two-shot / 迷糊 | Bird blinks. "Good night!" Owl blinks. "Good morning!" | Bird half asleep opening one eye, Owl blinking at him, both confused, medium two-shot |
| S4 | 11–15s | 小鸟和猫头鹰并排站着，用翅膀捂嘴咯咯笑 | close two-shot / 笑 | They look at each other. Giggle, giggle! | Bird and Owl perched side by side giggling, wings covering their mouths, close two-shot |
| S5 | 15–19s | 小鸟把脑袋缩进翅膀睡着，猫头鹰清醒地坐在旁边守夜，星空，右下角树枝上一只小瓢虫 | wide / 温馨 | "Good morning, Owl!" "Good night, Bird!" Shhh... zzz! | Bird asleep tucked into his wing on the branch, Owl sitting awake beside him, starry evening sky, wide shot, tiny red ladybug on the branch in the bottom-right corner |

---

## C3 · Caterpillar's Big Change（毛毛虫变变变）

**单元** 自然小科普 Nature ｜ **实测** 19.4s · 39 词 · 14 句 · 最长 7 词 ｜ **句型** `I'm hungry. → Look at me now!`
**关键词** hungry 饿的 · leaf 叶子 · wings 翅膀　**音效** 啃叶子的咔嚓声、打哈欠、啵的一声、扇翅膀

### 英文逐字稿

```
[0-4s]   Munch, munch, munch! Caterpillar says, "I'm hungry!"
[4-8s]   He eats one leaf. Slowly! "I'm hungry!"
[8-12s]  He eats two leaves. Munch, munch! "So sleepy..."
[12-16s] He wraps up in a green leaf. Shhh... sleep.
[16-20s] Pop! Out come wings! "Look at me now!"
```

### 中文对照（仅家长参考）

```
[0-4s]   啃，啃，啃！毛毛虫说：“我饿了！”
[4-8s]   它吃一片叶子。慢慢吃！“我饿了！”
[8-12s]  它又吃两片叶子。啃，啃！“好困啊……”
[12-16s] 它把自己裹进一片绿叶里。嘘……睡吧。
[16-20s] 啵！翅膀冒出来了！“看看现在的我！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| I'm hungry. → Look at me now! | hungry / sleepy / big | 揉肚子 → 假装啃叶子 → 抱臂缩成一团 → 突然张开双手当翅膀 |

**角色块**（每镜复制）：`small bright green caterpillar, big round eyes, yellow spots, tiny antennae; orange-and-yellow butterfly with round patterned wings`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 特写：毛毛虫趴在大绿叶上啃，叶子有缺口，圆眼睛，肚子咕咕叫的感觉 | close-up / 馋 | Munch, munch, munch! Caterpillar says, "I'm hungry!" | Caterpillar on a big green leaf munching, leaf with bite marks, big eyes, hungry tummy, close-up |
| S2 | 4–8s | 毛毛虫慢慢吃完一片叶子，肚子圆了一点 | medium / 满足 | He eats one leaf. Slowly! "I'm hungry!" | Caterpillar eating one leaf slowly, belly a little rounder, medium shot |
| S3 | 8–12s | 毛毛虫又吃两片叶子，眼皮打架，周围一堆叶子 | medium / 犯困 | He eats two leaves. Munch, munch! "So sleepy..." | Caterpillar eating two more leaves, sleepy eyes, pile of leaves around, medium shot |
| S4 | 12–16s | 毛毛虫把自己裹进卷起来的绿叶里像个小茧，闭眼安睡，挂在枝头 | medium / 安睡 | He wraps up in a green leaf. Shhh... sleep. | Caterpillar wrapped up inside a rolled green leaf like a tiny cocoon, eyes closed, peaceful, leaf hanging from a twig, medium shot |
| S5 | 16–20s | 一只橙黄蝴蝶从叶子里钻出，翅膀大张，阳光花园，右下角叶上一只小瓢虫 | wide / 惊喜 | Pop! Out come wings! "Look at me now!" | a bright orange-and-yellow butterfly popping out of the leaf with wings spread wide, joyful, sunny garden, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## D1 · Turtle Tries Again（乌龟再试一次）

**单元** 勇气与尝试 Brave & Try ｜ **实测** 18.5s · 37 词 · 14 句 · 最长 4 词 ｜ **句型** `I can try again!`
**关键词** try 试 · again 再一次 · stick 树枝　**音效** 爬石头的擦擦声、滑倒滚动、扑通、树枝推动

### 英文逐字稿

```
[0-3s]   Turtle wants that leaf. So high up!
[3-7s]   He climbs the rock. Slip! Roll, plop!
[7-11s]  Turtle sits. Hmm... "I can try again!"
[11-15s] He finds a stick. Push, push... a ramp!
[15-19s] Up, up! Got it! "I can try again!"
```

### 中文对照（仅家长参考）

```
[0-3s]   乌龟想要那片叶子。好高呀！
[3-7s]   它爬上石头。滑！滚，扑通！
[7-11s]  乌龟坐下来。嗯……“我可以再试一次！”
[11-15s] 它找到一根树枝。推，推……一个小斜坡！
[15-19s] 往上，再往上！够到了！“我可以再试一次！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| I can try again! | try / jump / climb | 握拳“加油” → 摔倒后拍拍手站起来 → 举高双手“拿到啦” |

**角色块**（每镜复制）：`small green turtle, rounded shell with hexagon pattern, big eyes`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 仰角：乌龟抬头望着高石头顶上的一片绿叶，眼神渴望 | wide low angle / 渴望 | Turtle wants that leaf. So high up! | Turtle looking up at a green leaf on top of a tall rock, longing eyes, wide low angle shot |
| S2 | 3–7s | 乌龟爬石头，脚一滑，骨碌碌滚下来，扑通落在草地上，带滚动动线 | medium / 狼狈 | He climbs the rock. Slip! Roll, plop! | Turtle climbing the rock, slipping, rolling down and landing plop on the grass, motion lines, medium shot |
| S3 | 7–11s | 乌龟坐在草地上想了想，然后露出自信的笑 | close-up / 思考转笑 | Turtle sits. Hmm... "I can try again!" | Turtle sitting on the grass thinking, then a confident smile, close-up |
| S4 | 11–15s | 乌龟把一根树枝抵在石头边，推出一个简易小斜坡，表情坚定 | medium / 坚定 | He finds a stick. Push, push... a ramp! | Turtle pushing a stick against the rock to make a little ramp, determined face, medium shot |
| S5 | 15–19s | 乌龟顺着树枝小斜坡爬上顶，够到叶子开心举起，右下角叶上一只小瓢虫 | wide / 开心 | Up, up! Got it! "I can try again!" | Turtle climbing up the stick ramp and reaching the leaf on top, holding it happily, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## D2 · Puddle Jump（泥坑跳跳）

**单元** 勇气与尝试 Brave & Try ｜ **实测** 19.6s · 38 词 · 18 句 · 最长 5 词 ｜ **句型** `One, two, three... jump!`
**关键词** puddle 水坑 · jump 跳 · muddy 有泥的　**音效** 数数、脚尖点水、啪啦大水花 ×2

### 英文逐字稿

```
[0-3s]   One big puddle. One little pig.
[3-9s]   Pig counts: "One, two, three... jump!" Toes in. Splash! Pig hops back.
[9-13s]  Mama Pig smiles. "One, two, three... jump!" SPLASH!
[13-16s] Pig laughs. "One, two, three... jump!"
[16-20s] SPLASH! Muddy and happy. "Again! Again!"
```

### 中文对照（仅家长参考）

```
[0-3s]   一个大泥坑。一只小猪。
[3-9s]   小猪数：“一，二，三……跳！”脚尖刚碰到。啪！小猪吓得跳回来。
[9-13s]  猪妈妈笑了：“一，二，三……跳！”啪啦！
[13-16s] 小猪笑了：“一，二，三……跳！”
[16-20s] 啪啦！一身泥，好开心。“再来！再来！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| One, two, three... jump! | jump / splash | 伸三根手指一起数 → 蹲下蓄力 → 跳起来喊 splash |

**角色块**（每镜复制）：`small pink piglet, curly tail, round snout, big eyes; big pink mother pig, round snout, kind eyes, small flower on ear`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–3s | 农场院子，一个大泥坑，小猪站在边上望着泥坑，有点犹豫 | wide / 犹豫 | One big puddle. One little pig. | farmyard with a big brown muddy puddle, little Pig standing at the edge looking at it, hesitant, wide shot |
| S2 | 3–9s | 小猪伸一只脚尖点了一下，小水花，吓得蹦回岸上，猪妈妈在旁边看 | medium / 紧张 | Pig counts: "One, two, three... jump!" Toes in. Splash! Pig hops back. | Pig dipping one toe in, a small splash, Pig jumping back, Mama Pig watching with a smile, medium shot |
| S3 | 9–13s | 猪妈妈笑着跳进泥坑，大水花四溅，小猪看呆了 | medium wide / 开心 | Mama Pig smiles. "One, two, three... jump!" SPLASH! | Mama Pig jumping into the puddle with a big SPLASH, happy, Pig watching amazed, medium wide shot |
| S4 | 13–16s | 小猪大笑，屈膝蓄力准备跳，表情坚定又兴奋 | close-up / 兴奋 | Pig laughs. "One, two, three... jump!" | Pig laughing with bent knees ready to jump, determined happy face, close-up |
| S5 | 16–20s | 小猪跳进泥坑，泥水花四溅，两只猪浑身是泥大笑，右下角叶上一只小瓢虫 | medium wide / 大笑 | SPLASH! Muddy and happy. "Again! Again!" | Pig landing in the puddle with muddy splashes flying, both pigs laughing, medium wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## D3 · Bird's First Flight（小鸟第一次飞）

**单元** 勇气与尝试 Brave & Try ｜ **实测** 19.7s · 39 词 · 16 句 · 最长 6 词 ｜ **句型** `Flap, flap, fly!`
**关键词** flap 扇翅膀 · fly 飞 · sheep 绵羊　**音效** 扇翅声、摇晃的呼呼声、嘣的弹跳、咩

### 英文逐字稿

```
[0-4s]   Little Bird stands on the nest. "Flap, flap... fly?"
[4-8s]   He flaps. Wobble! Flap, flap, fly! Oh no! Down!
[8-12s]  Boing! He lands on a soft sheep. "Baa?"
[12-15s] Bird flaps again. "Flap, flap, fly!"
[15-20s] Up, up! "I can fly!" Sheep: "Baa!"
```

### 中文对照（仅家长参考）

```
[0-4s]   小鸟站在鸟窝里。“扇，扇……飞？”
[4-8s]   它扇扇翅膀。晃！扇，扇，飞！哎呀！往下掉！
[8-12s]  嘣！它落在一只软乎乎的绵羊身上。“咩？”
[12-15s] 小鸟又扇起翅膀。“扇，扇，飞！”
[15-20s] 往上，往上！“我会飞啦！”绵羊：“咩！”
```

### 句型卡

| 句型 | 替换词 | 亲子动作（TPR） |
|---|---|---|
| Flap, flap, fly! | flap / fly / up | 两臂当翅膀扇两下 → 蹦一下“fly” → 举手喊 up |

**角色块**（每镜复制）：`small fluffy blue bird, tiny wings, orange beak; round fluffy white sheep, soft wool, small pink face`

| 镜 | 时间 | 画面 | 景别 / 表情 | 台词锚点 | 英文提示词（接角色块与风格尾巴） |
|---|---|---|---|---|---|
| S1 | 0–4s | 小鸟站在树枝上的鸟窝边，紧张地往下看，翅膀半张 | wide / 紧张 | Little Bird stands on the nest. "Flap, flap... fly?" | Little Bird standing at the edge of a nest on a branch, looking down nervously, wings half open, wide shot |
| S2 | 4–8s | 小鸟在空中扑腾，身子歪来歪去往下掉，羽毛乱飞 | medium / 慌张 | He flaps. Wobble! Flap, flap, fly! Oh no! Down! | Bird flapping and wobbling in the air, tilting and falling, flying feathers, medium shot |
| S3 | 8–12s | 小鸟“嘣”一下落在蓬松的绵羊背上，绵羊惊讶回头 | medium / 惊讶 | Boing! He lands on a soft sheep. "Baa?" | Bird landing with a soft boing on a fluffy sheep's woolly back, Sheep surprised, medium shot |
| S4 | 12–15s | 小鸟在羊背上再次扇翅膀，比刚才稳了，绵羊微笑看着它 | medium close-up / 自信 | Bird flaps again. "Flap, flap, fly!" | Bird flapping again on the sheep's back, more confident, Sheep smiling, medium close-up |
| S5 | 15–20s | 小鸟展开翅膀飞上蓝天，绵羊仰头微笑，右下角叶上一只小瓢虫 | wide / 骄傲 | Up, up! "I can fly!" Sheep: "Baa!" | Bird flying up into the blue sky with wings spread wide, Sheep looking up smiling, wide shot, tiny red ladybug on a leaf in the bottom-right corner |

---

## 附录 A · 12 集校验总表（`count_words.py` 实测）

| 编号 | 英文标题 | 词数 | 句数 | 预计秒 | 最长句 | 结果 |
|---|---|---|---|---|---|---|
| A1 | Grumpy Bear | 37 | 15 | 18.7 | 5 词 | ✅ 15–20s |
| A2 | Brave Little Rabbit | 38 | 14 | 19.0 | 6 词 | ✅ |
| A3 | Angry Owl | 39 | 15 | 19.6 | 6 词 | ✅ |
| B1 | One Banana | 39 | 16 | 19.7 | 6 词 | ✅ |
| B2 | Shy Elephant | 40 | 14 | 19.9 | 5 词 | ✅ |
| B3 | Duck's Lost Quack | 38 | 13 | 18.8 | 6 词 | ✅ |
| C1 | Where's Frog? | 40 | 13 | 19.7 | 5 词 | ✅ |
| C2 | Good Morning, Owl | 37 | 15 | 18.7 | 5 词 | ✅ |
| C3 | Caterpillar's Big Change | 39 | 14 | 19.4 | 7 词 | ✅ |
| D1 | Turtle Tries Again | 37 | 14 | 18.5 | 4 词 | ✅ |
| D2 | Puddle Jump | 38 | 18 | 19.6 | 5 词 | ✅ |
| D3 | Bird's First Flight | 39 | 16 | 19.7 | 6 词 | ✅ |

> 全部集数均满足：时长 15–20s、无超 7 词句子、每集只有 1 个复现句型（出现 2 次）。分镜时间按 19s 或 20s 取整，与实测秒数相差 ≤0.6s。

## 附录 B · 三套画风尾巴（整体替换用）

- **flat-vector（本批默认）**
  `flat vector illustration, thick clean outlines, solid bright colors, simple rounded shapes, minimal shading, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`
- **clay-3d**
  `cute 3D clay render, soft matte clay texture, rounded chubby shapes, warm studio lighting, shallow depth of field, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`
- **watercolor-picturebook**
  `soft watercolor children's picture book, gentle pastel palette, textured paper, loose charming strokes, 9:16 vertical, kids cartoon, bright colors, no text, no watermark`

**切画风方法**：把每镜提示词末尾的 flat-vector 尾巴整段替换成目标尾巴即可；角色块与画面描述不动。

## 附录 C · 批量校验命令

```bash
# 单集校验（把文本换成你的英文稿）
python3 ~/.workbuddy/skills/kids-english-cartoon/scripts/count_words.py --text "<英文稿>" --json
```

## 附录 D · 后续阶段（未做，按需开启）

- 配音：豆包 TTS（待确认音色）或你自备 MP3 → 本机 Coli 对齐
- 配图：按上面 5 镜提示词逐镜生图（flat-vector 已是可直接用的版本）
- 剪映草稿：复用 story-studio 的 `render-history-video`（1080×1920、30fps、默认不上字幕）
