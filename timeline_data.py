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
    dict(kind="main", name="钢铁与蒸汽", quest="MainCh1-2-GangTieJuTa",
         note="溪谷第二段主线，杀气塔一带"),
    dict(kind="boss", name="斧老大 彭猛", ach="ACH_014", note="主线必打"),
    dict(kind="boss", name="新娘阿花", ach="ACH_015", note="可选首领，掉【血肉花】前置"),
    dict(kind="boss", name="猎杀者 追命", ach="ACH_016", note="溪谷关底"),
    dict(kind="side", name="清理门户", quest="QingLiMenHu", note="屋顶老弓手，白赤练后他会死"),
    dict(kind="side", name="难言之隐", quest="NanYanZhiYin", note="铁匠"),
    dict(kind="side", name="希谷深处", quest="XiGuShenChu", note="紫色异闻 Deep in the Valley"),
    dict(kind="side", name="红房子入口 · 炸开", tag="xg.杀气塔.已炸开红房子入口",
         note="做完希谷深处拿杀气塔底钥匙，引爆炸开入口。※只是打开入口，还进不去"),
    dict(kind="side", name="四凶斧 · 拾书", quest="XiongFu", branch="1",
         who="四凶斧", note="残偶谷底拾书触发，7 本跨区收集"),
    dict(kind="side", name="隔绝楔子 ① 溪谷段", quest="GeJueXieZi", branch="1",
         who="隔绝楔子", note="杀气塔顶鬼差交浑源石；离开溪谷前必须交"),
    dict(kind="purple", name="泣声何来 ① 听哭声接取", quest="QiShengHeLai", branch="1",
         who="泣声何来", note="沿溪水前进听到女子哭声，接取点"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 1", quest="XueMaiJueXing", tp=("1", 0),
         who="血脉觉醒", note="悲泣溪谷龙柱铃铛"),

    # ==================== 阶段 2 · 血色森林 ====================
    dict(stage="血色森林", sub="林中杀机 · 白赤练是最大截止点"),
    dict(kind="main", name="林中杀机", quest="MainCh1-LinZhongShaJi",
         note="含虚空的幻象、蛇之倒影"),
    dict(kind="boss", name="剑痴 花千笑", ach="ACH_017", note="森林开场"),
    dict(kind="purple", name="虚空幻象", quest="XuKongHuanXiang", note="紫色异闻 Illusion of Inanis"),
    dict(kind="side", name="血肉花", quest="XueRouHua", tag="xg.玉儿.给玉儿血肉花",
         ach="ACH_038", note="玉儿；白赤练前必须交完"),
    dict(kind="side", name="见习医师", quest="JianXiYiShi", ach="ACH_038",
         note="3 味药材；击败荆野前交"),
    dict(kind="boss", name="亡命徒 荆野", boss=["BP_Monster_JingYe"], note="见习医师的截止点"),
    dict(kind="side", name="救死扶伤", quest="JiuSiFuShang", ach="ACH_038",
         note="救 4 名飞贼；白赤练前"),
    dict(kind="side", name="白山秘闻 ① 接取 · 救孟小师妹", quest="BaiShanMiWen", branch="S1",
         who="白山秘闻", note="兰兰接；白赤练前必须接"),
    dict(kind="side", name="妙手空空 ① 森林段", quest="MiaoShouKongKong", branch="1-1",
         who="妙手空空", note="小张三件，进陆家村前交清"),
    dict(kind="side", name="盗亦有道", quest="DaoYiYouDao", note="滑溜手血书"),
    dict(kind="boss", name="双蛇夫人 白赤练", ach="ACH_018",
         boss=["BP_Monster_ChiLian", "BP_Monster_ChiLian_P2"],
         note="★全游戏最大截止点，打完溪谷+森林的友好 NPC 变怪面"),
    dict(kind="purple", name="泣声何来 ② 森林哭声", quest="QiShengHeLai", branch="2",
         who="泣声何来", note="推进森林时再听到哭声，导航点与关底首领重合"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 2", quest="XueMaiJueXing", tp=("1", 1),
         who="血脉觉醒", note="血色森林龙柱铃铛，镜林红光洞窟内"),
    dict(kind="side", name="榕树之心 ① 血色森林", quest="RongShuZhiXin", tp=("1", 0),
         who="榕树之心", note="虚空幻象第二战后自动接"),

    # ==================== 阶段 3 · 陆家村 ====================
    dict(stage="陆家村", sub="无心的残余 · 当前主线"),
    dict(kind="main", name="无心的残余", quest="MainCh1-ShiXinCun", note="当前主线，分支 5 进行中"),
    dict(kind="side", name="归途 ① 接取 · 汇报通道", quest="GuiTu", branch="1",
         who="归途", note="老根头；★进庞镇前必须做到这步"),
    dict(kind="side", name="归途 ② 通道已开", quest="GuiTu", branch="2",
         who="归途", note="汇报后解锁"),
    dict(kind="side", name="兰家大少 ① 接取", quest="LanJiaGongZi", branch="1",
         who="兰家大少", note="兰公子；★进庞镇前必须做到这步"),
    dict(kind="side", name="兰家大少 ② 汇报通道", quest="LanJiaGongZi", branch="2",
         who="兰家大少", note=""),
    dict(kind="side", name="少主红丝带 ×5", quest="ShaoZhu", note="隐藏阶段与妖锯前置"),
    dict(kind="boss", name="组织少主 沐小葵", ach="ACH_019", note="5 条红丝带齐才有隐藏阶段"),
    dict(kind="side", name="人偶木心", quest="RenOuMuXin", note="歌女人偶"),
    dict(kind="side", name="一个不留", quest="YiGeBuLiu", note="飞贼秘籍 + 信徒必须选「不信奉」"),
    dict(kind="side", name="小翠 ① 接取", quest="XiaoCui", branch="1",
         who="小翠", note="先拾【无根仙露】再开门"),
    dict(kind="side", name="大黄", quest="DaHuang", note="幸存者小院旁"),
    dict(kind="side", name="入梦祈子", lost_if="ljc.女织.死亡",
         note="★三人偶水井铃铛 → 跳河到对岸 → 岔路右侧走到尽头院子 → 屋内床上戴大花面具的女织对话接取。"
              "存档里没有这条任务记录，且女织已有死亡标签，本轮大概率接不到了，进游戏异闻日志确认"),
    dict(kind="side", name="人偶中枢", quest="RenOuZhongShu", note="梦差密室开门进入"),
    dict(kind="side", name="狡兔三窟", quest="JiaoTuSanKu", note="收集"),
    dict(kind="side", name="妙手空空 ② 陆家村段", quest="MiaoShouKongKong", branch="3-1",
         who="妙手空空", note="小张分身"),
    dict(kind="purple", name="泣声何来 ③ 问珠儿", quest="QiShengHeLai", branch="3",
         who="泣声何来", note="珠儿推测「和弦」想指路，指向梅谷湖东北"),
    dict(kind="purple", name="湖心秘密 ① 拾蓝色记忆之花", quest="HuXinMiMi", branch="1",
         who="湖心秘密", note="★真结局硬条件；老根头家一带开启"),
    dict(kind="purple", name="湖心秘密 ② 梦差幻境", quest="HuXinMiMi", branch="2",
         who="湖心秘密", note=""),
    dict(kind="purple", name="幻术琵琶 ① 问珍妖", quest="HuanShuPiPa", branch="1",
         who="幻术琵琶", note="失心村一带遇珍妖，询问琵琶"),
    dict(kind="purple", name="昆仑三杰 ① 接取", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="正道大营外门铃铛东北约 10 米"),
    dict(kind="purple", name="传令者幻象",
         note="紫色异闻 The Herald's Illusion；人偶试验场 BOSS 后进传送门开始，"
              "通关给人偶舌头（开红房子的钥匙）。※存档无独立任务字段，以游戏内异闻日志为准"),

    # ==================== 阶段 4 · 庞镇 ====================
    dict(stage="庞镇", sub="死亡之镇 · 中枢枢纽"),
    dict(kind="main", name="死亡之镇 / 心之轨迹", note="下一张主线"),
    dict(kind="boss", name="舞狮尊主 烈焰", ach="ACH_020"),
    dict(kind="side", name="不灭侠胆", note="★幻鬼酒馆；6 名侠客跪地时必须抢先击杀"),
    dict(kind="side", name="勿相忘", note="★市集三楼；别先打疯婆子奎艳艳"),
    dict(kind="side", name="道剑佛心", note="幻鬼酒馆；青铜剑铸魂"),
    dict(kind="side", name="头牌花旦"), dict(kind="side", name="方块"),
    dict(kind="side", name="相煎何急"), dict(kind="side", name="慈母心"),
    dict(kind="side", name="再会兄长", note="黄家大宅；钥匙找牛掌柜"),
    dict(kind="boss", name="女妖 骨婉约", note="掉正道大营外门钥匙"),
    dict(kind="side", name="归途 ③ 后街调查尸体", quest="GuiTu", branch="3-A",
         who="归途", note="★进镇第一件事：后街故屋"),
    dict(kind="side", name="兰家大少 ③ 后街", quest="LanJiaGongZi", branch="3",
         who="兰家大少", note=""),
    dict(kind="purple", name="昆仑三杰 ② 找魏三船", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="庞镇后街井底，取正道大营外门钥匙"),
    dict(kind="purple", name="泣声何来 ④ 取幻刃开北门", quest="QiShengHeLai", branch="4",
         who="泣声何来", note="击败城镇西侧主线首领拿幻刃，解锁北侧通往梅谷湖的路"),
    dict(kind="purple", name="湖心秘密 ③ 集齐 4 张灭法面具", quest="HuXinMiMi", branch="3",
         who="湖心秘密", note="★真结局硬条件"),
    dict(kind="purple", name="幻术琵琶 ② 找幻鬼", quest="HuanShuPiPa", branch="2",
         who="幻术琵琶", note="珍妖的姐姐幻鬼在庞镇"),
    dict(kind="side", name="隔绝楔子 ② 庞镇段", quest="GeJueXieZi", branch="2",
         who="隔绝楔子", note="庞镇杀气塔"),
    dict(kind="side", name="妙手空空 ③ 庞镇段", quest="MiaoShouKongKong", branch="4-1",
         who="妙手空空", note="当场交，只捡不交不算"),
    dict(kind="side", name="榕树之心 ② 庞镇", quest="RongShuZhiXin", tp=("1", 1),
         who="榕树之心", note=""),

    # ==================== 阶段 5 · 正道大营 ====================
    dict(stage="正道大营", sub="昆仑支柱 · 两个致命顺序"),
    dict(kind="main", name="昆仑支柱", note="庞镇后街井底拿外门钥匙"),
    dict(kind="boss", name="七星剑阵 大师兄", ach="ACH_021",
         note="支路；掉校场钥匙 + 长柄金瓜/玉双环"),
    dict(kind="side", name="白山秘闻 ② 收尾", quest="BaiShanMiWen", branch="PBZQuestBranch_4",
         who="白山秘闻", ach="ACH_034", note="★乌冷霜 → 看毕桃桃肉身 → 最后才进校场打玉璧"),
    dict(kind="boss", name="廿一号 剑偶玉璧", note="★顺序错则白山秘闻直接断"),
    dict(kind="side", name="魔教之女", note="★鸽舍红衣女剑客绝对不要打，走锁链"),
    dict(kind="side", name="崇拜大侠的小雪", note="乱葬岗；击败食尸雪后"),
    dict(kind="purple", name="昆仑三杰 ③ 开外门进入", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="回陆家村地图，用钥匙开正道大营外门"),
    dict(kind="purple", name="昆仑三杰 ④ 前往校场", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="一路杀到大营深处"),
    dict(kind="side", name="妙手空空 ④ 大营段", quest="MiaoShouKongKong", branch="5-1",
         who="妙手空空", note=""),
    dict(kind="side", name="榕树之心 ③ 正道大营", quest="RongShuZhiXin", tp=("1", 2),
         who="榕树之心", note="人面榕树，进大营后台阶上山崖"),

    # ==================== 阶段 6 · 梅谷湖 ====================
    dict(stage="梅谷湖", sub="杀气驱动船 · 真结局主战场"),
    dict(kind="main", name="杀气驱动船", note="紫色异闻 Sha-Chi Powered Boat"),
    dict(kind="purple", name="虚荣之诱", note="紫色异闻 Allure of Vanity"),
    dict(kind="boss", name="风雪刀客", ach="ACH_025"),
    dict(kind="boss", name="游龙 / 烟千岁 / 独眼弓客", ach="ACH_028", note="独步烟波"),
    dict(kind="purple", name="泣声何来 ⑤ 囚山找源头", quest="QiShengHeLai", infer=True,
         who="泣声何来", note="登上囚山神龛，击败首领找哭声源头"),
    dict(kind="purple", name="湖心秘密 ④ 击败全部至高者", quest="HuXinMiMi", branch="S4",
         who="湖心秘密", ach="ACH_032", note="★真结局硬条件"),
    dict(kind="purple", name="幻术琵琶 ③ 修复琵琶 · 梅谷湖", quest="HuanShuPiPa", branch="3",
         who="幻术琵琶", note="琴弦在梅谷湖，击败烟千岁获得"),
    dict(kind="side", name="妙手空空 ⑤ 梅谷湖段", quest="MiaoShouKongKong", branch="6-1",
         who="妙手空空", note=""),
    dict(kind="side", name="榕树之心 ④ 梅谷湖", quest="RongShuZhiXin", tp=("1", 3),
         who="榕树之心", note=""),
    dict(kind="purple", name="血脉觉醒 · 龙柱 3", quest="XueMaiJueXing", tp=("1", 2),
         who="血脉觉醒", note="梅谷湖 · 湖中龙柱船坞（外岛），乘杀气驱动船往东"),

    # ==================== 阶段 7 · 枷笼山 ====================
    dict(stage="枷笼山", sub="进戏梦山庄前最后一段"),
    dict(kind="boss", name="昆仑叛教者 荒行子", ach="ACH_022"),
    dict(kind="boss", name="横刀 毕峰", ach="ACH_030"),
    dict(kind="side", name="英雄悲歌", note="★掉影之武装【墨血无痕】"),
    dict(kind="side", name="赎罪名单", note="★最终必须选『这样并不能洗去你的罪孽』"),
    dict(kind="side", name="白雪儿", note="★依赖赎罪名单选对，否则不出现"),
    dict(kind="side", name="小翠 ② 后半", quest="XiaoCui", branch="3", who="小翠", note=""),
    dict(kind="purple", name="昆仑三杰 ⑤ 荒行子", quest="KunLunSanJie", infer=True,
         who="昆仑三杰", note="任务收尾"),
    dict(kind="side", name="榕树之心 ⑤ 枷笼山", quest="RongShuZhiXin", tp=("1", 4),
         who="榕树之心", ach="ACH_040", note="★进戏梦山庄后本区封锁"),

    # ==================== 闸口 ====================
    dict(stage="进戏梦山庄前", sub="单向门 · 过门枷笼山永久封锁"),
    dict(kind="purple", name="赤红庄园 · 开门击败炎茹", quest="HongFangZi", branch="1",
         note="★不是进溪谷就能去：入口在溪谷杀气塔底（已炸开），但要人偶舌头才开得了门。"
              "舌头来自「传令者幻象」——陆家村人偶试验场 BOSS 后出现的传送门。"
              "打完枷笼山荒行子才推得动，里面掉灭法面具"),
    dict(kind="boss", name="活人偶清道夫", ach="ACH_023", note="红房子链断则一起错过"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 4", quest="XueMaiJueXing", tp=("1", 3),
         who="血脉觉醒",
         note="梅谷湖 · 幻术师遗迹（四护法之镜）。★要回梅谷湖，且需集齐 4 张灭法面具 —— 所以排在红房子之后"),
    dict(kind="gate", name="青蛇屋蛇首机关",
         note="★开门前回头确认：上面所有跨区线都清了没有"),

    # ==================== 阶段 8 · 戏梦山庄 ====================
    dict(stage="戏梦山庄", sub="碧血照重明 · 单向推进"),
    dict(kind="main", name="碧血照重明", note="穿过山庄"),
    dict(kind="boss", name="虎炮 雷当", ach="ACH_024"),
    dict(kind="side", name="隔绝楔子 ③ 冰雪森林段", quest="GeJueXieZi", branch="3",
         who="隔绝楔子", note="山庄之后森林结冰，回血色森林杀气塔交第三块"),
    dict(kind="purple", name="血脉觉醒 · 龙柱 5", quest="XueMaiJueXing", tp=("1", 4),
         who="血脉觉醒", ach="ACH_033",
         note="★幻境庄园（Mirage Estate）带顶走廊铃铛附近；进断魂山「最后的钟声」前必须完成，完成即解锁成就"),

    # ==================== 阶段 9 · 断魂山 ====================
    dict(stage="断魂山", sub="霜雪正堪行 · 终局"),
    dict(kind="main", name="霜雪正堪行", note="★最后的钟声，进去就出不来"),
    dict(kind="boss", name="力者 + 锯者", ach="ACH_026"),
    dict(kind="boss", name="三大鬼差", ach="ACH_031"),
    dict(kind="boss", name="蒙花", ach="ACH_027", note="普通结局最终 Boss"),
    dict(kind="side", name="隔绝楔子 ④ 收尾", quest="GeJueXieZi", branch="S2",
         who="隔绝楔子", ach="ACH_037", note="断魂山道最后一次见鬼差"),
    dict(kind="ach", name="真结局 昭昭心与血", ach="ACH_013", note="全部紫色异闻 + 5 龙柱"),
]
