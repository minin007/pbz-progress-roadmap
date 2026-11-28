"""时间轴长图：一条连续主线，地图只是节点上的标签。

布局：序号 | 日期 | [地图] | 名称 | 类型 | 跨区任务 | …… | 状态
地图切换画成时间轴上的一个小记号，不是分组标题。
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from roadmap import Save, build, summary, KIND_LABEL, MAIN_SLOT  # noqa: E402

from fonts import font  # noqa: E402


BG = (18, 16, 14)
FG = (232, 226, 216)
DIM = (139, 132, 121)
GOLD = (201, 162, 39)
GREEN = (46, 194, 126)
AMBER = (245, 166, 35)
GREY = (122, 117, 110)
BLUE = (74, 158, 255)
RED = (229, 72, 77)
MAP_BG = (38, 33, 27)
MAP_FG = (196, 172, 126)

COL = {"done": GREEN, "active": AMBER, "todo": GREY, "locked": RED,
       "item": BLUE}
KIND_COL = {"main": (143, 184, 222), "purple": (196, 160, 232),
            "side": (168, 176, 164), "boss": (232, 160, 143),
            "ach": (232, 212, 143), "gate": (240, 160, 160)}

W = 1180
PAD = 38
NODE_H = 44
SWITCH_H = 40
SPINE = PAD + 96          # 时间轴竖线的 x（序号+日期之后）
X_SEQ = PAD
X_DATE = PAD + 30
X_MAP = SPINE + 16
MAP_W = 72
X_NAME = X_MAP + MAP_W + 12


def friendly(ev):
    if ev.startswith("第") and "处" in ev:
        return ev
    if ev.startswith("成就 ACH_"):
        return "成就已解锁"
    if ev == "未到达":
        return "未到达"
    if ev.startswith("BOSS 已击杀"):
        return "已击杀"
    if ev.startswith("节点已达成"):
        return "已达成"
    if ev.startswith("分支 ") and "已完成" in ev:
        return "该段已完成"
    if ev.startswith("分支 ") and "进行中" in ev:
        return "该段进行中"
    if ev.startswith("分支 ") and "未解锁" in ev:
        return "未解锁"
    if ev.endswith("已完成"):
        return "任务已完成"
    if "进行中" in ev:
        if "（" in ev and "）" in ev:
            return "进行中 · " + ev[ev.index("（") + 1:ev.rindex("）")]
        return "进行中"
    return ev


def wrap(text, fnt, width, draw):
    out, line = [], ""
    for ch in text:
        if draw.textlength(line + ch, font=fnt) > width:
            out.append(line)
            line = ch
        else:
            line += ch
    if line:
        out.append(line)
    return out


def main():
    save = Save(MAIN_SLOT)
    rows = build(save)
    s = summary(save, rows)

    stages = [r for r in rows if r["type"] == "stage"]
    cur_idx = next((i for i, r in enumerate(stages) if r["current_stage"]), 0)
    split_after = stages[cur_idx]["name"]

    parts = [1, 2]
    if "--part" in sys.argv:
        parts = [int(x) for x in sys.argv[sys.argv.index("--part") + 1].split(",")]

    for part in parts:
        if part == 1:
            subset, inside = [], False
            for r in rows:
                if r["type"] == "stage":
                    if inside:
                        break
                    if r["name"] == split_after:
                        inside = True
                subset.append(r)
        else:
            subset, hit, after = [], False, False
            for r in rows:
                if r["type"] == "stage":
                    if hit:
                        after = True
                    elif r["name"] == split_after:
                        hit = True
                        continue
                if after:
                    subset.append(r)
        render(subset, s, part)


def render(rows, s, part):
    f_title = font(27)
    f_sub = font(13)
    f_node = font(14)
    f_tiny = font(11)
    f_map = font(11)

    MAXW = Image.new("RGB", (10, 10))
    dm = ImageDraw.Draw(MAXW)
    NOTE_X = X_NAME
    NOTE_W = W - PAD - NOTE_X - 150

    heights = []
    for r in rows:
        if r["type"] == "stage":
            heights.append(SWITCH_H)
        else:
            lines = len(wrap(r["note"], f_tiny, NOTE_W, dm)) if r.get("note") else 0
            heights.append(NODE_H + max(0, lines - 1) * 14)

    H = PAD * 2 + 112 + sum(heights) + 12
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((PAD, PAD), f"影之刃零 · 推进时间轴（{part}/2）", font=f_title, fill=FG)
    d.text((PAD, PAD + 36),
           f"{s['hours']}h · 第 {s['cycle']+1} 轮 · 剩余 {s['days_left']} 天 · "
           f"成就 {s['ach']}/66 · 完成 {s['counts']['done']} / 进行 {s['counts']['active']} "
           f"/ 未到达 {s['counts']['todo']} / 错过 {s['counts']['locked']}",
           font=f_sub, fill=DIM)

    # 表头
    hy = PAD + 72
    d.text((X_SEQ, hy), "#", font=f_tiny, fill=(96, 90, 82))
    d.text((X_DATE, hy), "日期", font=f_tiny, fill=(96, 90, 82))
    d.text((X_MAP, hy), "地图", font=f_tiny, fill=(96, 90, 82))
    d.text((X_NAME, hy), "节点", font=f_tiny, fill=(96, 90, 82))
    d.line([PAD, hy + 18, W - PAD, hy + 18], fill=(45, 41, 36), width=1)

    y = hy + 40
    d.line([SPINE, y, SPINE, H - PAD - 10], fill=(52, 47, 41), width=2)

    for r, h in zip(rows, heights):
        if r["type"] == "stage":
            cur = r["current_stage"]
            # 地图切换 = 时间轴上的一个小三角记号，不是分组标题
            cy = y + 12
            d.polygon([(SPINE - 6, cy - 5), (SPINE + 2, cy), (SPINE - 6, cy + 5)],
                      fill=AMBER if cur else (118, 106, 90))
            label = "进入 " + r["name"]
            d.text((X_MAP, y + 4), label, font=f_map,
                   fill=(255, 217, 138) if cur else MAP_FG)
            lw = d.textlength(label, font=f_map)
            if cur:
                d.text((X_MAP + lw + 10, y + 5), "← 现在这里", font=f_tiny,
                       fill=(127, 196, 232))
            if r.get("sub"):
                d.text((X_MAP, y + 18), r["sub"], font=f_tiny, fill=(104, 96, 84))
            y += h
            continue

        c = COL[r["code"]]
        # 序号
        d.text((X_SEQ, y + 8), f"{r['seq']:02d}", font=f_tiny, fill=(70, 65, 58))
        # 日期
        if r.get("date"):
            d.text((X_DATE, y + 8), r["date"], font=f_tiny, fill=(132, 124, 110))
        # 轴点
        d.ellipse([SPINE - 5, y + 11, SPINE + 5, y + 21], fill=c, outline=BG, width=2)
        # 地图徽章
        mp = r.get("map", "")
        mw = d.textlength(mp, font=f_map) + 10
        d.rounded_rectangle([X_MAP, y + 6, X_MAP + mw, y + 22], radius=2, fill=MAP_BG)
        d.text((X_MAP + 5, y + 7), mp, font=f_map, fill=MAP_FG)

        # 名称
        d.text((X_NAME, y + 4), r["name"], font=f_node,
               fill=FG if r["code"] != "todo" else (184, 178, 168))
        nw = d.textlength(r["name"], font=f_node)
        lx = X_NAME + nw + 7
        kind = KIND_LABEL.get(r["kind"], "")
        d.text((lx, y + 7), kind, font=f_tiny, fill=KIND_COL.get(r["kind"], DIM))
        lx += d.textlength(kind, font=f_tiny) + 8

        if r.get("who"):
            wt = "跨区·" + r["who"]
            if d.textlength(wt, font=f_tiny) > 150:
                wt = wt[:9] + "…"
            d.text((lx, y + 7), wt, font=f_tiny, fill=(186, 164, 108))

        # 右侧状态
        ev = friendly(r["evidence"])
        if d.textlength(ev, font=f_tiny) > 150:
            ev = ev[:18] + "…"
        d.text((W - PAD - d.textlength(ev, font=f_tiny), y + 7), ev, font=f_tiny,
               fill=(88, 130, 106) if r["code"] == "done" else
                    (178, 138, 70) if r["code"] == "active" else (96, 92, 86))

        # 备注（换行）
        if r.get("note"):
            yy = y + 23
            for line in wrap(r["note"], f_tiny, NOTE_W, d):
                d.text((X_NAME, yy), line, font=f_tiny, fill=(124, 118, 108))
                yy += 14
        y += h

    d.text((PAD, H - PAD),
           f"存档 {s['date']} · 按推进时间排序，地图为标签 · "
           f"仅 BranchLocked / QC_Failed 记为已错过",
           font=f_tiny, fill=(84, 78, 70))

    out = ROOT / f"roadmap-detail-{part}.png"
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
