# 影之刃零 · 进度时间轴生成器

从你自己的《影之刃零》(Phantom Blade Zero) 存档里读出真实进度，生成一张**按推进时间排序**的路线图：
哪些做完了、现在该做哪一步、哪条跨区任务断在第几环、哪些点一过就永久错过。

> 只读。不修改存档、不注入游戏、不联网上传任何数据。

![跨区任务线](docs/screenshots/task-lines.png)

<sub>图不显示？[点这里直接打开](https://github.com/minin007/pbz-progress-roadmap/blob/main/docs/screenshots/task-lines.png)（GitHub 的图片代理在国内常被阻断）</sub>

---

## 它解决什么问题

这游戏的支线大量跨地图跨章节：「泣声何来」要跑 5 张图，「隔绝楔子」分 4 段，「妙手空空」每张图交一次。
按地图列的攻略表，看到一半就分不清「现在这张图里，哪些事是必须做的」。

这个工具按**推进时间**排一条主线，地图只作为节点上的标签；跨区任务拆成步骤节点，钉在各自该发生的阶段。
所以任何一步漏了，都会在那个阶段显形，而不是只在起点标一句「后面记得做」。

![推进时间轴](docs/screenshots/timeline-1.png)

<sub>图不显示？[点这里直接打开](https://github.com/minin007/pbz-progress-roadmap/blob/main/docs/screenshots/timeline-1.png)</sub>

---

## 快速开始

```bash
pip install -r requirements.txt

python refresh.py        # 读你的存档，解密出 save_snapshot/*.json
python roadmap.py        # 生成 roadmap.md + roadmap.html
python render_png.py     # 生成 roadmap.png（跨区任务线）
python render_detail.py  # 生成 roadmap-detail-1/2.png（推进时间轴）
```

打开 `roadmap.html` 就是可交互版，顶部有「现在该做」。

**游戏目录找不到时**，两种方式指定：

```bash
set PBZ_GAME=D:\SteamLibrary\steamapps\common\PBZ
# 或
python refresh.py --game "D:\SteamLibrary\steamapps\common\PBZ"
```

脚本会自动从 Steam 注册表和 `libraryfolders.vdf` 里找库目录，通常不用管。

### 关于解码器

`refresh.py` 需要一个 Oodle Kraken 解码器 `pbz_codec.dll`。本仓库不直接分发这个二进制，
运行下面这条命令自动获取（来自 MIT 授权的 PBZ-Editor 发行包，约 43MB，断点续传）：

```bash
python fetch_codec.py
```

也可以自己去 [PBZ-Editor releases](https://github.com/qry6868/PBZ-Editor/releases) 下载，
从 `PBZ-Editor/_internal/native/pbz_codec.dll` 取出，放到本目录，或设置 `PBZ_CODEC` 环境变量指向它。

---

## 判定规则（这个最容易搞错）

存档里任务分支有四种状态，**只有后两种才算真错过**：

| 值 | 含义 | 算不算错过 |
|---|---|---|
| `BranchCompleted` | 已完成 | — |
| `BranchActivating` | 进行中 | — |
| `BranchLocked` | 已锁死 | ✅ |
| `BranchType::None` | **尚未解锁** | ❌ 正常待推进 |
| `QC_Failed` | 任务失败 | ✅ |

把 `None` 当成「错过」是最常见的误判，会导致虚报一堆损失。

节点状态按优先级取证据：

1. **成就** `__Achievements__.UnlockedIds` —— 最硬
2. **BOSS** `BossRecord.*.Records.*.KillCount > 0`
3. **进度标签** `EventPipeline.GlobalTags` 的中文标签（如 `xg.玉儿.给玉儿血肉花`）—— 最细
4. **任务分支** `Narrative.NarrativeSavedQuests.X.BranchType`
5. **人工标注** `manual="done"` —— 兜底，见下

当前所在阶段用 `BellManager.RecentlyInteractedAtByMap` 的铃铛时间戳判定，
不能用「第一个进行中节点」——已通过的地图里还挂着跨区任务，会误判。

### 两个容易踩的坑

**分步任务的「进行中」会骗人。** 像小翠线这种 ①②③ 跨图的，第一步早就做完了，
但整条线的分支仍是 `BranchActivating`，自动判定会显示「进行中」，看着像还有活没干。
所以数据里留了 `manual` 字段，直接把结论写死：

```python
dict(name="小翠 ① 陆家村接取", manual="done", manual_note="已接取 · 余下在枷笼山")
```

**别拿任务整体状态当单个节点的状态。** 这是同一个坑的根源：任务没结束 ≠ 这个节点没做完。
现在的做法是能按字段判就按字段判，判不出来就人工标注，绝不拿 QC 状态糊上去。

**分支号 ≠ 步骤号。** `BranchID` 是内部顺序，跟攻略写的「第几步」完全不保证一致。
拿 branch 3 去判「攻略第 3 步」必然错位。正确做法是找那一步专属的 `GlobalTags`，
比如陆家村找珍妖交任务那一步，有 `dfclk.珍妖.泣声何来` 和 `dfclk.珍妖.幻术琵琶` 两条标签，
用它判就不会错。

### 道具层

除了任务节点，还有一类 `kind="item"` 的道具节点（🎒），记的是**会永久错过的关键物品**
——钥匙、解药、开门道具这类。它们不参与待办统计，状态一律显示「道具 · 按位置取」，
因为存档里没有可靠的背包字段，硬判只会误报。

### 名词以游戏内为准

这游戏是中文原生的，**存档里那些中文标签就是官方写法**（`mfzf.击杀.炎茹`、`ljc.萤火意识之花.6`），
比攻略站转抄和英文译名都可靠。

所以遇到人名、地名、任务名对不上时，判定顺序是：

1. 存档 `GlobalTags` 里的中文标签
2. 游戏内 UI / 异闻日志
3. 一手攻略（kungfupunk、wikily、game8、bladezero.wiki 这类有实测内容的）
4. 聚合站 —— **基本不要信**

第 4 条是踩出来的坑：`18183` / `163` / `study.ccynice` 这类站大量用 AI 洗稿，
会编出不存在的 NPC 名和不存在的村落名。本项目的「珠儿」「失心村」就是这么来的，
存档里查无此人此地，最后是靠 `dfclk.珍妖.*` 标签才纠正过来。




---

## 技术细节

### 存档位置

```
<SteamLibrary>\steamapps\common\PBZ\ProjectPBZ\Saved\SaveGames\Steam\<SteamID64>\PBZSaveGame.sav
```

它不在 `%LOCALAPPDATA%`。同目录的 `1RealTime/` `2Hourly/` `3Daily/` 是游戏自己的滚动备份，
改名覆盖主存档就能回档。

### PBZS v3 容器

- 头 12 字节明文：`PBZS` + ver + flags + uint16 槽数 + uint32 目录长度
- 之后是加密目录块，再之后每槽一个密封块
- 密封块前导 36 字节：`PBZS 01 01 00 00` + nonce(12) + **GCM tag(16)** + 密文
- AES-256-GCM 注意：tag 在密文**前面**，解密时要拼成 `ciphertext + tag`
- 槽偏移量相对 payload 起点（12 + 目录长度），**不是**相对文件头
- 载荷压缩：`0` 裸 / `1` zlib / `2` Oodle Kraken

### 密钥从哪来

不硬编码、不分发。运行时从你自己的 `PBZ.exe` 里恢复：
搜 UTF-16LE 字符串 `sealed but block is PLAINTEXT`，在其后 64 字节范围内找 64 字节材料，
前 32 与后 32 异或得到候选密钥，再用存档目录块的 GCM 认证验证。

### 目录结构

```
roadmap.py          时间线装配 + HTML/Markdown 渲染
timeline_data.py    ← 时间线数据，改节点只动这个文件
refresh.py          解密存档
fetch_codec.py      获取 Kraken 解码器
render_png.py       跨区任务线图
render_detail.py    推进时间轴长图
fonts.py            跨平台中文字体查找
save_snapshot/      解密后的存档 JSON（.gitignore 排除，你的数据不会进仓库）
```

---

## 已知限制

- **只支持 Steam 版**存档布局
- 游戏更新后密钥偏移可能变，脚本会做锚点搜索兜底；若仍失败说明加密方式改了
- 两条跨区任务（昆仑三杰、泣声何来最后一步）在存档里的分支号与攻略步骤对不上，
  只能按顺序推定「当前该推哪步」，不精确到字段
- 「传令者幻象」在存档里没有对应任务类，进度以游戏内异闻日志为准
- 时间轴的日期来自各任务分支的 `DirtyTime`；BOSS/成就类节点没有独立日期，留空

---

## 免责声明

- 仅供查看**自己账号的本地存档**，用于规划个人游戏进度
- 不修改存档、不提供作弊功能、不含任何游戏资源或密钥
- 不含第三方二进制；`pbz_codec.dll` 由使用者自行从 MIT 授权项目获取
- 与 S-Game 无关，非官方工具

## 致谢

- [PBZ-Editor](https://github.com/qry6868/PBZ-Editor) —— PBZS 容器结构与 MIT 授权的 Kraken 解码器
- [oozextract](https://github.com/lvlvllvlvllvlvl/oozextract) —— 开源 Oodle 解码实现

## License

MIT
