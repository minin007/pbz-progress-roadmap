"""时间线数据：按实际推进顺序，任务拆成节点挂到它发生的阶段。

一条跨区任务 = 多个节点，每个节点在自己的阶段里独立判定状态。
这样任何一步漏了都会在对应阶段显形，不会只在起点标一次。

字段：
  stage/sub      阶段标记
  kind           main 主线 / purple 紫色异闻 / side 支线 / boss 首领 / ach 结局 / gate 闸口
  name           节点显示名（跨区任务带 ① ② ③ 步骤号）
  quest          存档里的任务类名
  branch         该节点对应的分支号
  tp             龙柱/榕树这类「一支多任务点」的 (分支号, 索引)
  ach            成就 ID
  boss           BossRecord 键名列表
  tag            进度标签
  who            跨区任务名（用于分组着色与图例）
  note           说明
"""

TIMELINE = [
    # ==================== 阶段 1 · 悲泣溪谷 ====================
    dict(stage="悲泣溪谷", sub="开局 · 逆流而上"),
    dict(kind="main", name="逆流而上", quest="MainCh1-NiLiuErShang",
         note="摆脱官道追兵 → 借道驿站 → 穿瀑布山洞"),
    dict(kind="main", name="钢铁巨塔", quest="MainCh1-2-GangTieJuTa",
         note="溪谷第二段主线，杀气塔一带"),
    dict(kind="boss", name="斧老大 彭猛", ach="ACH_014", note="主线必打"),
    dict(kind="boss", name="新娘阿花", ach="ACH_015",
         note="★溪谷杀气塔一层最里面有密道通往她，打赢掉武器【红妆鬼斩】；"
              "她身上的血肉花是玉儿线的关键前置"),
    dict(kind="item", name="浑源经脉仪",
         note="★神级饰品（加弹反与闪避判定）：溪谷杀气塔底，用杀气炉探火孔开关打开。"
              "开关在杀气塔一层用完可以拆下来带走，在这里再用一次"),
    dict(kind="item", name="古甲残片",
         note="红房子传送点附近拾取。第一章进不去红房子，但这件在屋外就能拿"),
    dict(kind="item", name="追命锁链",
         note="第一章主线 BOSS 掉落。后面两处收集都要用它飞/勾："
              "开端之地飞悬崖对面拿【正气凌然】，杀气塔底紫色宝箱拿黑石碎片 03"),
    dict(kind="boss", name="猎杀者 追命", ach="ACH_016", note="溪谷关底"),
    dict(kind="side", name="清理门户", quest="QingLiMenHu",
         note="驿站传送点屋顶的老弓手接取，完成得【影之武装·羽弓】。"
              "★第二章后续剧情会让驿站支线断掉，越早做越好"),
    dict(kind="side", name="难言之隐", quest="NanYanZhiYin",
         note="驿站传送点，一堵要用巨凶斧劈开的墙；靠近触发接取，"
              "击败斧老大后能劈开进去，拿线索后回驿站交任务。★同样会被第二章剧情掐断"),
    dict(kind="item", name="坚岩护腕",
         note="驿站老弓手右侧房子里躲着一个人，打完斧老大后跟他对话，"
              "再去斧老大关押处（传送点）的坟墓互动获得。★第二章剧情断掉就没"),
    dict(kind="side", name="溪谷深处", quest="XiGuShenChu", note="紫色异闻 Deep in the Valley"),
    dict(kind="side", name="血肉花", quest="XueRouHua", tag="xg.玉儿.给玉儿血肉花",
         ach="ACH_038",
         note="杀气塔一层有隐藏入口 → 打隐藏 BOSS 新娘阿花 → 得血肉花交给玉儿。"
              "★交完才能在庞镇推进后续，拿到饰品【开光玉佩】"),
    dict(kind="boss", name="亡命徒 荆野", boss=["BP_Monster_JingYe"], note="见习医师的截止点"),
    dict(kind="side", name="见习医师", quest="JianXiYiShi", ach="ACH_038",
         note="击败斧老大后玉儿会来驿站接取，草药位置在地图上标着；"
              "★必须在打败第二章关底荆野之前交完"),
    dict(kind="side", name="三面混沌",
         note="悲泣溪谷 · 圣母像裂缝铃铛附近接取。★易错过：打镜林那一战之前要拿齐 5 样"
              "（其一：游医 / 其二：寒冰与混沌 / 其三：三魂合一 / 带有三种字迹的残页 / "
              "关于『玉琮』的研究笔录，都在戏梦山庄）；并先铸好炽刃，"
              "用它打败卅四号·混沌魔偶『玉琮』。关联奖杯四释『玉』囚"),

    dict(kind="side", name="风车", lost_if="xg.货郎.变怪死亡",
         note="悲泣溪谷 · 圣母像山洞附近接，帮货郎找回带给女儿的风车，再回驿站交给他。"
              "★死档：货郎后来会变成怪面并死亡（存档有 xg.货郎.变怪死亡），"
              "接不到了。打完白赤练驿站的人也会消失"),
    dict(kind="item", name="杀气塔底部钥匙",
         note="溪谷深处通关奖励，拿它进杀气塔底部，炸开红房子入口"),
    dict(kind="side", name="红房子入口 · 炸开", tag="xg.杀气塔.已炸开红房子入口",
         note="做完溪谷深处拿杀气塔底钥匙，引爆炸开入口。※只是打开入口，还进不去"),
    dict(kind="side", name="凶斧 · 拾书", quest="XiongFu", branch="1",
         who="凶斧", note="残偶谷底拾书触发，7 本跨区收集"),
    dict(kind="side", name="隔绝楔子 ① 溪谷段", quest="GeJueXieZi", branch="1",
         who="隔绝楔子", note="杀气塔顶鬼差交浑源石；离开溪谷前必须交"),
    dict(kind="purple", name="泣声何来 ① 听哭声接取", quest="QiShengHeLai", branch="1",
         who="泣声何来", note="沿溪水前进听到女子哭声，接取点"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 1", quest="XueMaiJueXing", tp=("1", 0),
         who="血脉觉醒", note="悲泣溪谷龙柱铃铛"),

    # ==================== 阶段 2 · 血色森林 ====================
    dict(stage="血色森林", sub="林中血，镜中蛇 · 白赤练是最大截止点"),
    dict(kind="main", name="林中血，镜中蛇", quest="MainCh1-LinZhongShaJi",
         note="含虚空的幻象、蛇之倒影"),
    dict(kind="boss", name="剑痴 花千笑", ach="ACH_017", note="森林开场"),
    dict(kind="purple", name="虚空幻象", quest="XuKongHuanXiang", note="紫色异闻 Illusion of Inanis"),
    dict(kind="side", name="救死扶伤", quest="JiuSiFuShang", ach="ACH_038",
         note="飞贼营地接玉儿的支线，完成得饰品【静心小葫芦】；★打完白赤练就拿不到了"),
    dict(kind="side", name="白山秘闻 ① 接取 · 救孟小师妹", quest="BaiShanMiWen", branch="S1",
         who="白山秘闻", note="飞贼营地桥上接取；★白赤练前必须接"),
    dict(kind="side", name="妙手空空 ① 森林段", quest="MiaoShouKongKong", branch="1-1",
         who="妙手空空", note="飞贼营地旁攀爬进小张藏身处救他，领奖励（三件套算一个收集）；进陆家村前交清"),
    dict(kind="side", name="盗亦有道", quest="DaoYiYouDao",
         note="亡命徒陷阱左边篝火旁的敌人，击败得遗书；去飞贼营地交任务，"
              "★对话答案就写在遗书上；打完白赤练拿不到"),
    dict(kind="item", name="弦音", tag="quest.弦音.记忆之花6", quest="XianYin",
         note="★白赤练的硬前提：集齐 6 朵才解锁 NPC 助战（弦者），也才掉饰品【弦音护符】。"
              "分布：铁狂场地后续通路右手边 → 遗冢地 → 遗冢地向下雾林石边 → "
              "镜林深处前山崖 → 镜林深处传送点 → 三面幻境传送门中间"),
    dict(kind="boss", name="双蛇夫人 白赤练", ach="ACH_018",
         boss=["BP_Monster_ChiLian", "BP_Monster_ChiLian_P2"],
         note="★全游戏最大截止点，打完溪谷+森林的友好 NPC 变怪面"),
    dict(kind="purple", name="泣声何来 ② 森林哭声", quest="QiShengHeLai", branch="2",
         who="泣声何来", note="推进森林时再听到哭声，导航点与关底首领重合"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 2", quest="XueMaiJueXing", tp=("1", 1),
         who="血脉觉醒", note="血色森林龙柱铃铛，镜林红光洞窟内"),
    dict(kind="item", name="猎手链镰", note="龙柱 2 和龙柱 5 的开门钥匙，没有就进不去"),
    dict(kind="side", name="以彼之道",
         note="血色森林 · 杀气塔六层。前置：先和玉妖对话（第一次对话之后），且沐小葵要满足额外剧情条件（5 条少主丝带）。"
              "内容：只装备主武器『妖锯』+ 影之武装『铁拳套』挑战玉妖铁鬼。\n"
              "★风险：存档有 ljc.沐小葵.玉妖铁鬼死亡 标签，但 YiBiZhiDao 从未接取 —— 很可能已经错过"),
    dict(kind="side", name="拳心",
         note="在『冰雪覆盖的镜林』中寻找铁拳门主的墓碑（血色森林 · 遗冢地附近）。"
              "前置：先和铁鬼对话，且沐小葵满足额外剧情条件（5 条少主丝带）。\n"
              "★现在做不了：要等第十章下大雪，雪后镜林才开放"),
    dict(kind="side", name="榕树之心 ① 血色森林", quest="RongShuZhiXin", tp=("1", 0),
         who="榕树之心",
         note="地图右下角「迷雾消散处」传送点，跳下山崖进湖，与榕树互动进挑战场，打赢得榕树之心"),

    # ==================== 阶段 3 · 陆家村 ====================
    dict(stage="陆家村", sub="失心村 · 当前主线"),
    dict(kind="main", name="失心村", quest="MainCh1-ShiXinCun", note="当前主线，分支 5 进行中"),
    dict(kind="side", name="归途 ① 接取 · 汇报通道", quest="GuiTu", branch="1",
         who="归途", note="老根头；★进庞镇前必须做到这步"),
    dict(kind="side", name="归途 ② 通道已开", quest="GuiTu", branch="2",
         who="归途", note="汇报后解锁"),
    dict(kind="side", name="兰家大少 ① 接取", quest="LanJiaGongZi", branch="1",
         who="兰家大少", note="兰公子；★进庞镇前必须做到这步"),
    dict(kind="side", name="兰家大少 ② 汇报通道", quest="LanJiaGongZi", branch="2",
         who="兰家大少", note=""),
    dict(kind="side", name="少主", quest="ShaoZhu",
         note="集齐 5 个少主丝带信物，打沐小葵会多一个阶段，"
              "掉落武器【妖锯】与铁拳套铸魂材料碎片；★打 BOSS 前必须收满，否则永久错过"),
    dict(kind="boss", name="组织少主 沐小葵", ach="ACH_019", note="5 条红丝带齐才有隐藏阶段"),
    dict(kind="item", name="琥珀碎片 04",
         note="打完关底 BOSS 看完 CG，回头右手边树下有个宝箱。"
              "★漏了要回电梯废墟卡进踩开关上去拿"),
    dict(kind="side", name="人偶木心", quest="RenOuMuXin",
         note="幽蓝萤火之庙旁听歌女子处接取，她丈夫在幸存者小院，之后跟地图指引走"),
    dict(kind="side", name="一个不留", quest="YiGeBuLiu",
         note="回第二章飞贼营地杀小张洞下面的狂化飞贼拿『飞贼的秘籍』，"
              "去第三章碧海大师场地那扇关着的门旁给受伤飞贼；信徒对话必须选「不信奉」。"
              "★避箭护符要在下井前做完，下井后推剧情再回来这个飞贼会死"),
    dict(kind="side", name="小翠 ① 陆家村接取", quest="XiaoCui", branch="1",
         manual="done", manual_note="已接取 · 余下在枷笼山",
         who="小翠", note="小翠家的门；后续在枷笼山继续，无根仙露那边才拿得到"),
    dict(kind="side", name="大黄 ① 接取", quest="DaHuang", manual="done",
         manual_note="已接取 · 余下在庞镇",
         who="大黄",
         note="幸存者小院北屋，和面戴大花面具昏睡的猎户对话，得『猎户的犬铃』。"
              "陆家村只有接取这一步，没别的可做 —— 下个节点在庞镇"),
    dict(kind="side", name="入梦祈子", lost_if="ljc.女织.死亡",
         note="★三人偶水井铃铛 → 跳河到对岸 → 岔路右侧走到尽头院子 → 屋内床上戴大花面具的女织对话接取。"
              "注意：不接也不影响饰品【慈母护符】（那件是水井左侧主线道路尽头房子门口怪掉落），"
              "所以它只是一条支线，不卡收集。存档无任务记录且女织已死亡，进游戏异闻日志确认"),
    dict(kind="item", name="杀气琥珀 02",
         note="三人偶水井传送点后方断桥处，跳下桥右转有 NPC。"
              "★一定要先跟 NPC 对话，再去前面杀小怪拿记忆玫瑰，回来再对话；先杀怪会卡 BUG 拿不到"),
    dict(kind="item", name="萤火意识之花 ×6",
         tag="ljc.萤火意识之花.6",
         note="★真结局支线的前置。位置：兰公子藏身处右侧木板跳下 → 三人偶水井边断桥跳下左转溪流尽头 → "
              "大廊桥附近斧劈门处 → 机关巨怪残骸进屋跳缺口 → 大廊桥过桥右手房子梯子下去 → 幽蓝萤火之庙庙里"),
    dict(kind="boss", name="隐藏 BOSS 操偶师 荡秽", tag="ljc.击杀.荡秽",
         note="集齐 6 朵萤火意识之花后，从幽蓝萤火之庙右侧进入隐藏区域；打赢掉武器【操偶铃铛】，"
              "并正式开启陆家村的挑战地点"),
    dict(kind="boss", name="挑战地点 · 炎茹", tag="mfzf.击杀.炎茹",
         note="★真结局支线：陆家村梯田，梯田铃铛右侧的红色稻草人（盾牌傀儡训练场对面），"
              "互动进试炼场。掉【炎茹的面具】，四张灭法面具之一。"
              "※名字以存档标签为准：炎茹（攻略里的颜如/颜茹是转抄）"),
    dict(kind="side", name="梦差幻境 ① 第 1 只眼", tag="rozs.人偶中枢.1只眼喊话",
         who="梦差幻境",
         note="人偶试验场 BOSS 后开传送门 → 梦差密室 → 坐电梯下到人偶中枢，"
              "遇见挂在百根丝线上的三眼人偶，睁开第 1 只眼。剩余第 2、3 只眼在大营和枷笼山"),
    dict(kind="side", name="狡兔三窟 ② 陆家村", tag="jtsk.狡兔三窟.2",
         who="狡兔三窟",
         note="共 5 处藏匿点，小张分身：血色森林（飞贼营地旁）→ 陆家村 → 庞镇 → 梅谷湖 → 戏梦山庄竹林小径。"
              "本处是陆家村这一站，第 1 处已在血色森林做完"),
    dict(kind="side", name="妙手空空 ② 陆家村段", quest="MiaoShouKongKong", branch="3-1",
         who="妙手空空", note="小张分身"),
    dict(kind="purple", name="泣声何来 ③ 问珍妖", tag="dfclk.珍妖.泣声何来",
         who="泣声何来",
         note="陆家村找珍妖交任务——『隐隐约约的哭声』和【幻术琵琶】都在她这交。"
              "珍妖指路：『弦者在北边的山中』，之后去枷笼山山顶的宗祠找哭声来源"),
    dict(kind="purple", name="湖心秘密 ① 拾蓝色记忆之花", quest="HuXinMiMi", branch="1",
         who="湖心秘密", note="★真结局硬条件；老根头家一带开启"),
    dict(kind="purple", name="湖心秘密 ② 梦差幻境", quest="HuXinMiMi", branch="2",
         who="湖心秘密", note=""),
    dict(kind="purple", name="幻术琵琶 ① 问珍妖", tag="dfclk.珍妖.幻术琵琶",
         who="幻术琵琶",
         note="陆家村找珍妖问琵琶的事。珍妖同时管【幻术琵琶】和『隐隐约约的哭声』两条线，一次交完"),
    dict(kind="purple", name="昆仑三杰 ① 接取", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="正道大营外门铃铛东北约 10 米"),

    # ==================== 阶段 4 · 庞镇 ====================
    dict(stage="庞镇", sub="死镇 · 中枢枢纽"),
    dict(kind="main", name="死镇", note="庞镇主线，进镇后推进"),
    dict(kind="main", name="机关船", note="紫色异闻 Sha-Chi Powered Boat"),
    dict(kind="side", name="白头客",
         note="庞镇旧酒窖。前置：进庞镇、能到旧酒窖。"
              "在旧酒窖调查三处与白头客有关的痕迹，跟随任务追踪推进，三处确认后任务结束。"
              "※任务类 BaiTouKe，你的存档里还没接"),
    dict(kind="main", name="心之踪迹", note="紧接死镇的主线"),
    dict(kind="boss", name="舞狮馆深处", ach="ACH_020"),
    dict(kind="side", name="不灭侠胆", 
         note="幻鬼酒馆找紫衣头领接取。推图会遇到绿色血条的正道统领友军"
              "（庞镇 2 个：戏声缥缈水塘、贫民窟；大营 4 个），"
              "★必须在他变异前击杀，变异就永久错过记忆之花（变异太多还会少任务奖励）。"
              "打完七星剑阵大师兄回幻鬼酒馆交任务，可换提取器并在地图标注记忆之花"),
    dict(kind="item", name="黑石碎片（后街）",
         note="后街乘凉处往前，经过圣母像供奉点后的小巷；"
              "★先杀背大罐子的自爆怪，它最后自爆会把掉落的黑石碎片炸没"),
    dict(kind="side", name="勿相忘", note="★市集三楼；别先打疯婆子奎艳艳"),
    dict(kind="side", name="风与火",
         note="庞镇后街。击败火刀队长与双锏毕锋，各取一颗杀气改造核心。"
              "★两人都是强化怪面，开打前补满状态"),
    dict(kind="side", name="故有的人物",
         note="庞镇旧酒窖。调查两处与故人有关的痕迹，跟随任务追踪推进，两处确认后结束"),
    dict(kind="side", name="琵琶弹奏",
         note="庞镇。循着琵琶声找到弹奏者，听完一曲并对话即结束"),
    dict(kind="main", name="四大蛇屋",
         note="青赤黑白四座蛇屋。后街青蛇屋找线索 → 血色森林赤蛇屋拿蛇眼/蛇信/蛇牙 → "
              "庞镇镇南水塘找能烧开荆棘的喷火武器 → 梅谷湖白蛇屋用龙形令牌开 → "
              "回后街青蛇屋开蛇形机关"),
    dict(kind="side", name="道剑佛心",
         note="幻鬼酒馆接取。天玄青铜剑铸魂：青蛇屋附近用锁链上房顶后爬梯，"
              "穿过很多罐子的地下，出口跳下去附近铁炉互动；苦叶寺珠串铸魂后续在酒馆交"),
    dict(kind="side", name="头牌花旦",
         note="幻鬼酒馆里四个舞女对话后接取，跟指引去天香阁顶层与跳舞红衣女子互动拿道具，回酒馆交"),
    dict(kind="side", name="方块", note="幻鬼酒馆接取"),
    dict(kind="side", name="相煎何急",
         note="舞狮馆大门附近石桥旁，拾取记忆之花时接取"),
    dict(kind="side", name="慈母心",
         note="后山凉亭向前，沿悬崖屋顶绕行，途中紫色宝箱里有地窖钥匙、宝箱下面是记忆之花；"
              "拾花即触发支线，后续到老根头家传送点附近地窖用钥匙开门"),
    dict(kind="side", name="再会兄长",
         note="幻鬼酒馆里坐椅子上的胖掌柜对话接取，拿到黄家大寨钥匙；"
              "去大寨搜四个碎片合成，回来再跟他对话推进"),
    dict(kind="item", name="烈焰狮头",
         note="★庞镇探索核心：舞狮馆内用游龙头灭火拿到狮头铸魂，修好后可以点燃各地路障。"
              "后山的路障在戏声缥缈的水塘传送点附近；不开路障进不了后山"),
    dict(kind="boss", name="挑战地点 · 湖心秘密",
         note="老根头家传送点向前走左转，路中心有个稻草人、周围一圈黄色符咒，互动进 BOSS 战"),
    dict(kind="boss", name="挑战地点 · 大榕树",
         note="青蛇屋传送点出发不过桥，从左边跳下到水行帮主 BOSS 场地，打完继续往水里走就是榕树"),
    dict(kind="boss", name="女妖 骨婉约", note="掉正道大营外门钥匙"),
    dict(kind="side", name="大黄 ② 庞镇找狗", quest="DaHuang", branch="1",
         who="大黄",
         note="戏声缥缈的水塘铃铛 → 向东 → 窄巷 → 顺滑索落地 → 进院子，"
              "找到已经死去的金色猎犬并互动，任务即完成"),
    dict(kind="side", name="归途 ③ 后街调查尸体", quest="GuiTu", branch="3-A",
         who="归途", note="★进镇第一件事：后街故屋"),
    dict(kind="side", name="兰家大少 ③ 后街", quest="LanJiaGongZi", branch="3",
         who="兰家大少", note=""),
    dict(kind="purple", name="昆仑三杰 ② 找魏三船", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="庞镇后街井底，取正道大营外门钥匙"),
    dict(kind="purple", name="泣声何来 ④ 取幻刃开北门", quest="QiShengHeLai", branch="4",
         who="泣声何来",
         note="击败城镇西侧主线首领拿幻刃，解锁北侧通往梅谷湖的路。"
              "★★泣声何来的第 3、4 步必须在进庞镇「青蛇屋」外围之前做完，"
              "一进青蛇屋这条任务就中断了。这不是终点：真正完成在枷笼山，见后面收尾节点"),
    dict(kind="purple", name="湖心秘密 ③ 集齐 4 张灭法面具", quest="HuXinMiMi", branch="3",
         who="湖心秘密",
         note="★真结局硬条件。已确认的一张是炎茹（陆家村梯田稻草人）；"
              "另外三张分布在其他稻草人挑战里，具体 BOSS 名以游戏内为准（攻略说法不一致）"),
    dict(kind="item", name="灭法面具 ×4",
         note="集齐 4 张才能开四护法之镜（龙柱 4）。已确认的一张是炎茹（陆家村梯田稻草人），"
              "最后一张在红房子双人战；其余两张在别的稻草人挑战。"
              "★红房子不打就永远凑不齐"),
    dict(kind="item", name="幻刃", note="泣声何来④ 需要，开庞镇北门通往梅谷湖"),
    dict(kind="purple", name="幻术琵琶 ② 找幻鬼", quest="HuanShuPiPa", branch="2",
         who="幻术琵琶", note="珍妖的姐姐幻鬼在庞镇"),
    dict(kind="side", name="隔绝楔子 ② 庞镇段", quest="GeJueXieZi", branch="2",
         who="隔绝楔子", note="庞镇杀气塔"),
    dict(kind="side", name="妙手空空 ③ 庞镇段", quest="MiaoShouKongKong", branch="4-1",
         who="妙手空空", note="当场交，只捡不交不算"),
    dict(kind="side", name="榕树之心 ② 庞镇", quest="RongShuZhiXin", tp=("1", 1),
         who="榕树之心", note=""),

    # ==================== 阶段 5 · 正道大营 ====================
    dict(stage="正道大营", sub="主线同名 · 两个致命顺序"),
    dict(kind="purple", name="梦差幻境 ② 第 2 只眼",
         who="梦差幻境",
         note="大营附近的传送门进三眼人偶领域，睁开第 2 只眼"),
    dict(kind="main", name="喋血之路",
         note="★这一章的真主线（MainCh3-DieXueZhiLu）。进入血色森林，"
              "找到刻有蛇信、蛇牙的两座雕像，分别取回蛇信和蛇牙，两件集齐即结束"),
    dict(kind="main", name="正道大营",
         note="★游戏内的任务类其实是 Demo-ZDDY（分类 Demo），不是正式主线 —— "
              "正式主线里这一章叫『喋血之路』（MainCh3-DieXueZhiLu，血色森林蛇信蛇牙两座雕像）。"
              "进大营：庞镇后街井底拿外门钥匙"),
    dict(kind="boss", name="七星剑阵", ach="ACH_021", quest="QiXingJianZhen",
         note="支路；掉校场钥匙 + 长柄金瓜 + 玉双环。本身也是个收集任务："
              "★集齐 6 朵七星弟子的记忆之花再去打（开地图追踪后键鼠按 V 开导航）"),
    dict(kind="boss", name="挑战地点 · 大榕树（夕阳小径）",
         note="夕阳小径传送点向前一点，右手边有锁链互动点，勾上去就是。"
              "★打之前先把附近的东西捡了，榕树倒了就捡不了"),
    dict(kind="item", name="长柄金瓜",
         note="主线掉落。用途：砸开大营里几处特殊地板——夕阳小径旁的杀气琥珀 01、"
              "巨锤客旁的地道（进去出来就是跑图的白点位置）"),
    dict(kind="side", name="白山秘闻 ② 收尾", quest="BaiShanMiWen", branch="PBZQuestBranch_4",
         who="白山秘闻", ach="ACH_034",
         note="★顺序死记：先把白山秘闻做完，再进校场打剑偶玉壁。"
              "校场在地图北边，要钥匙开门，钥匙是七星剑阵 BOSS 掉的；抢先打玉壁会永久错过饰品【残破容器】"),
    dict(kind="boss", name="廿一号 剑偶玉璧", note="★顺序错则白山秘闻直接断，饰品也拿不到"),
    dict(kind="side", name="魔教之女", 
         note="鸽舍传送点附近触发；上鸽舍屋顶遇到【红衣女剑客】，★绝对别打死，从旁边的锁链逃走。"
              "之后打七星剑阵会触发剧情，多拿饰品【同心双鱼佩】和记忆之花"),
    dict(kind="side", name="崇拜大侠的小雪", note="乱葬岗；击败食尸雪后"),
    dict(kind="purple", name="昆仑三杰 ③ 开外门进入", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="回陆家村地图，用钥匙开正道大营外门"),
    dict(kind="purple", name="昆仑三杰 ④ 前往校场", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="一路杀到大营深处"),
    dict(kind="side", name="榕树之心 ③ 正道大营", quest="RongShuZhiXin", tp=("1", 2),
         who="榕树之心", note="人面榕树，进大营后台阶上山崖"),

    # ==================== 阶段 6 · 梅谷湖 ====================
    dict(stage="梅谷湖", sub="机关船 · 真结局主战场"),
    dict(kind="side", name="妙手空空 ④ 梅谷湖段", quest="MiaoShouKongKong", branch="5-1",
         who="妙手空空", note="梅谷村小张藏身处；这边只能拿到部分宝藏，其余要后面的剧情"),
    dict(kind="purple", name="浮华引",
         note="梅谷湖 · 梅谷乐坊船坞铃铛附近接取。关联奖杯独步烟波"),
    dict(kind="side", name="白影",
         note="梅谷湖 · 幻术师遗迹铃铛附近多处可接之一"),
    dict(kind="item", name="杀气塔下部通道",
         note="★只能坐船去，走陆地到不了。梅谷湖唯一需要开船才能到的区域"),
    dict(kind="purple", name="虚荣之诱", note="紫色异闻 Allure of Vanity"),
    dict(kind="boss", name="风雪刀客", ach="ACH_025"),
    dict(kind="boss", name="游龙 / 烟千岁 / 独眼弓客", ach="ACH_028", note="独步烟波"),
    dict(kind="purple", name="湖心秘密 ④ 击败全部至高者", quest="HuXinMiMi", branch="S4",
         who="湖心秘密", ach="ACH_032", note="★真结局硬条件"),
    dict(kind="purple", name="幻术琵琶 ③ 修复琵琶 · 梅谷湖", quest="HuanShuPiPa", branch="3",
         who="幻术琵琶", note="琴弦在梅谷湖，击败烟千岁获得"),
    dict(kind="side", name="榕树之心 ④ 梅谷湖", quest="RongShuZhiXin", tp=("1", 3),
         who="榕树之心", note=""),
    dict(kind="purple", name="血脉觉醒 · 龙柱 3", quest="XueMaiJueXing", tp=("1", 2),
         who="血脉觉醒", note="梅谷湖 · 湖中龙柱船坞（外岛），乘机关船往东"),

    # ==================== 阶段 7 · 枷笼山 ====================
    dict(stage="枷笼山", sub="进戏梦山庄前最后一段"),
    dict(kind="purple", name="梦差幻境 ③ 第 3 只眼",
         who="梦差幻境",
         note="★第 3 只眼睁开时掉两件关键道具：人偶舌头（开红房子）与水晶人偶眼·阴（至高者前置）"),
    dict(kind="item", name="白山密令",
         note="初入枷笼山，道路右手边遇到一个女侠，对话后离开走一段会听到她叫你，回去就能拿"),
    dict(kind="side", name="山门前初见小翠爷爷", note="枷笼山入口，第一个要对话的人"),
    dict(kind="side", name="遇见力者 · 救笼中男人",
         note="打到力者时，先把旁边笼子里的人救出来，给饰品【绝望护符】。★必须在横刀前救"),
    dict(kind="side", name="救拿酒罐子的 NPC", note="触发支线【横刀】。★必须在横刀 BOSS 前救"),
    dict(kind="side", name="放下笼子救柳义", note="触发支线【英雄悲歌】。★必须在横刀 BOSS 前救"),
    dict(kind="boss", name="横刀 毕峰", ach="ACH_030",
         note="★关键节点 1：打之前确保前面笼子里的人全都救出来了 —— 小翠爷爷、力者旁的男人、"
              "拿酒罐子的 NPC、空中的柳义。漏一个就整条支线错过"),
    dict(kind="side", name="横刀", quest="JiangHuRenShi",
         note="击杀横刀队长（毕峰）后，回去告知江湖豪杰。注意任务类名是 JiangHuRenShi"),
    dict(kind="item", name="无根仙露",
         note="★横刀·毕峰战场走左侧岩石上的楼梯（凉亭后的石头上）。这是陆三迁唯一的解药"),
    dict(kind="item", name="脱落的牢笼拉杆",
         note="横刀战场附近破屋/笼子里拿，后面放橙色光点的笼子要用它，笼内是【英雄悲歌】的任务道具"),
    dict(kind="side", name="交付【横刀】", note="打完横刀回去交任务"),
    dict(kind="side", name="开门 · 与小翠爷爷二次对话", note="打开山门后找小翠爷爷再谈一次"),
    dict(kind="side", name="推倒大树 · 救虚弱男子",
         note="涉及支线【勿相忘】；接取点在庞镇市集传送点附近，幻术琵琶破除障碍的屋内 3 楼。"
              "★必须在疯婆子 BOSS 前把大树推倒、人救出来"),
    dict(kind="side", name="铁面 · 接取赎罪名单",
         note="遇到头疼欲裂的铁面；先跟后面女子对话，再回来跟他多谈几次才能接"),
    dict(kind="boss", name="疯婆子",
         note="★关键节点 2：打之前必须已经（1）与小翠爷爷二次对话（2）推倒大树救出虚弱男子"),
    dict(kind="side", name="小翠 ② 枷笼山 · 救陆三迁", quest="XiaoCui", branch="2",
         who="小翠",
         note="★顺序死板：拿无根仙露 → 开门对话 → 放笼子交仙露。不给仙露这条线直接断。"
              "推荐提前存档：有概率卡 BUG 卡在半空或摔死，白白错过"),
    dict(kind="item", name="粗糙煌心",
         note="推进【小翠】支线，在圣母娘娘宗祠再遇小翠爷爷时获得；拿到才能摸铃铛"),
    dict(kind="item", name="绝地求生令", note="圣母娘娘宗祠内，荒行子记忆之花旁边"),
    dict(kind="side", name="正义蒙尘", note="枷笼山 · 圣母娘娘宗祠铃铛附近接取，记忆之花收集线"),
    dict(kind="side", name="记忆之花",
         note="枷笼山。前置：进入枷笼山。找到并触碰全部六朵『荒行子』记忆之花即结束。"
              "地点可参考正义蒙尘的收集攻略；六处：横刀平台西侧崖中木结构、铁杀营地北侧跑墙旁、"
              "横刀平台西北木平台尸体、宗祠外山门铃铛前、附近滑墙下层尸体、宗祠东侧建筑尸体。"
              "※任务类 MemoryFlower，你的存档里还没接"),
    dict(kind="side", name="英雄悲歌", note="★拉杆放下笼子拿任务道具，交付后掉影之武装【墨雪无痕】"),
    dict(kind="side", name="赎罪名单",
         note="★关键节点 3：最终必须选『并不能洗去你的罪孽』，选错白雪儿不出现"),
    dict(kind="side", name="白雪儿", note="★赎罪名单选对后才出现，接完去庞镇完成"),
    dict(kind="boss", name="昆仑叛教者 荒行子", ach="ACH_022"),
    dict(kind="gate", name="泣声何来 · 枷笼山收尾",
         note="★荒行子打完后，跳到他场地底部，与和弦的遗体互动，泣声何来才真正完成。"
              "奖励影之武装【虚空华扇】。这一步不做，任务就永远卡在未完成"),
    dict(kind="purple", name="昆仑三杰 ⑤ 荒行子", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="任务收尾"),
    dict(kind="side", name="榕树之心 ⑤ 枷笼山", quest="RongShuZhiXin", tp=("1", 4),
         who="榕树之心", ach="ACH_040",
         note="主线必经之路上就能看到大榕树，互动即完成。★商店里还能买两颗，"
              "天赋树点不齐大概就是没买。★进戏梦山庄后本区封锁"),

    # ==================== 闸口 ====================
    dict(stage="进戏梦山庄前", sub="单向门 · 过门枷笼山永久封锁"),
    dict(kind="purple", name="红房子 · 开门击败守关 Boss", quest="HongFangZi", branch="1",
         note="★不是进溪谷就能去：入口在溪谷杀气塔底（已炸开），但要人偶舌头才开得了门。"
              "舌头来自三眼人偶第 3 只眼（枷笼山）。★枷笼山打完才推得动。"
              "里面是双人战：拾荒傀儡 + 冰术修士，掉【湖心秘密】的最后一张灭法面具，"
              "打完悲泣溪谷完成度可到 100%。※Boss 名字存档里查不到，以游戏内显示为准"),
    dict(kind="item", name="人偶舌头",
         note="三眼人偶睁开第 3 只眼时掉落，红房子大门（一个没舌头的人偶）的钥匙"),
    dict(kind="boss", name="活人偶清道夫", ach="ACH_023", note="红房子链断则一起错过"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 4", quest="XueMaiJueXing", tp=("1", 3),
         who="血脉觉醒",
         note="梅谷湖 · 幻术师遗迹（四护法之镜）。★要回梅谷湖，且需集齐 4 张灭法面具 —— 所以排在红房子之后"),
    dict(kind="gate", name="梅谷湖雪山 · 开门",
         note="★集齐 4 张灭法面具才能进（3 张来自各属性稻草人挑战，第 4 张在红房子）。"
              "★区域内部不能传送，走之前把每个铃铛范围的东西清干净再往前，"
              "漏了只能退回最初铃铛重走一遍"),
    dict(kind="gate", name="青蛇屋蛇首机关",
         note="★开门前回头确认：上面所有跨区线都清了没有"),

    # ==================== 阶段 8 · 戏梦山庄 ====================
    dict(stage="戏梦山庄", sub="碧血照重明 · 单向推进"),
    dict(kind="main", name="破局", note="断魂之后的主线收尾"),
    dict(kind="main", name="碧血照重明", note="穿过山庄"),
    dict(kind="boss", name="虎炮 雷当", ach="ACH_024"),
    dict(kind="side", name="妙手空空 ⑤ 戏梦山庄段", quest="MiaoShouKongKong", branch="6-1",
         who="妙手空空",
         note="★收集品一定要交给戏梦山庄的小张！交给别处的小张有 bug，拿不到对应奖励（月雷华灯）"),
    dict(kind="side", name="隔绝楔子 ③ 冰雪森林段", quest="GeJueXieZi", branch="3",
         who="隔绝楔子", note="山庄之后森林结冰，回血色森林杀气塔交第三块"),
    dict(kind="boss", name="雪后血色森林 · 三面魔偶",
         note="★进断魂山前先去血色森林：推进山庄后会解锁雪后赤色森林，白赤练原位置出现三面魔偶。"
              "★★必须用炽刃（长形黑伤铸魂）打，不用就任务失败；先去见少主 3 人再打会有额外助战"),
    dict(kind="item", name="龙柱", quest="LongZhu",
         note="★和『血脉觉醒』是两个任务：血脉觉醒是完成五处试炼，这条是找到并触碰各处的龙柱。"
              "第一处在悲泣溪谷龙柱附近"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 5", quest="XueMaiJueXing", tp=("1", 4),
         who="血脉觉醒", ach="ACH_033",
         note="★幻境庄园（Mirage Estate）：连廊传送点沿右边连廊一直走，尽头断开处有钩锁，"
              "勾过去一直走就是龙柱。进断魂山「最后的钟声」前必须完成，涉及真结局"),
    dict(kind="item", name="傩面碎片 喜 / 怒 / 哀",
         note="傩面戏台传送点旁有个老头，集齐三块碎片找他合成拿饰品【百相傩面】。★任务没有任何提示"),

    # ==================== 阶段 9 · 断魂山 ====================
    dict(stage="断魂山", sub="断魂 / 破局 · 终局"),
    dict(kind="gate", name="进断魂山前 · 最后清点",
         note="★两道硬门槛：（1）隔绝楔子三个杀气塔的浑源石全都交给鬼差，否则接不到后续支线、"
              "少一个铸魂材料；（2）支线【小翠】的后续——最后的正道营地传送点附近找陆解远对话。"
              "两条都办完再进，进去就出不来"),
    dict(kind="main", name="断魂", note="★最后的钟声，进去就出不来"),
    dict(kind="boss", name="力者 + 锯者", ach="ACH_026",
         note="★打之前先找陆解远对话（最后的正道营地传送点附近），不对话少一个铸魂材料"),
    dict(kind="side", name="断指",
         note="断魂山，游戏数据里没有固定地点；前置是先拿到虎炮（得自雷当）"),
    dict(kind="side", name="残存之物",
         note="击杀里武林中的上官斩（游戏数据里没有固定地点，按任务追踪走）"),
    dict(kind="boss", name="三大鬼差", ach="ACH_031"),
    dict(kind="boss", name="蒙花", ach="ACH_027", note="普通结局最终 Boss"),
    dict(kind="side", name="隔绝楔子 ④ 收尾", quest="GeJueXieZi", branch="S2",
         who="隔绝楔子", ach="ACH_037", note="断魂山道最后一次见鬼差"),
    dict(kind="gate", name="结局分支 · 听虚空怎么说",
         note="进最终结局地点前，虚空会提示未完成的事："
              "『已经做好完全准备』→ 真结局；『有很重要的事没完成』→ 湮灭；"
              "『你自己的事情解决了吗』→ 龙吟。全成就的话不需要打多个结局"),
    dict(kind="ach", name="真结局 昭昭心与血", ach="ACH_013", note="全部紫色异闻 + 5 龙柱"),
]
