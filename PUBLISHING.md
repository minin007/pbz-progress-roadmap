# 发布到 GitHub

本地仓库已初始化：`main` 分支，17 个跟踪文件，约 1 MB。

## 建仓库

打开 https://github.com/new

| 字段 | 值 |
|---|---|
| Repository name | `pbz-progress-roadmap` |
| Description | `影之刃零存档进度解析 —— 按推进时间生成任务路线图，跨区任务拆步骤，标注易错过节点` |
| Add README / .gitignore / license | **都不要勾**，本地已有，勾了会冲突 |

## 推送

```bash
git remote add origin https://github.com/<用户名>/pbz-progress-roadmap.git
git push -u origin main
```

首次推送会弹出 Git Credential Manager 的浏览器登录。

## 补全仓库信息

Topics：`phantom-blade-zero` `save-parser` `game-tools` `python` `roadmap`

## 日常更新

```bash
git add -A
git commit -m "说明改了什么"
git push
```

## 截图更新策略

`docs/screenshots/` 里那三张是**文档配图，不是进度快照**。

- **游戏进度变了 → 不更新截图**。仓库里的图只是让人看懂工具长什么样，不需要跟着你的存档走
- **只有 HTML 结构大改才重新截**：比如时间轴改成卡片、跨区任务线改了排布、加了新板块
- 本地每次跑脚本都会重新生成 `roadmap.png` / `roadmap-detail-*.png`，这些是被 `.gitignore` 掉的，本来就不进仓库

需要更新时手动拷过去：

```bash
cp roadmap.png docs/screenshots/task-lines.png
cp roadmap-detail-1.png docs/screenshots/timeline-1.png
cp roadmap-detail-2.png docs/screenshots/timeline-2.png
```

## 仓库里刻意不含的内容

| 内容 | 原因 | 使用者怎么得到 |
|---|---|---|
| `save_snapshot/*.json` | 个人游戏存档数据 | 跑 `refresh.py` 生成自己的 |
| `pbz_codec.dll` | 第三方二进制，不代发 | 跑 `fetch_codec.py` 自动获取 |
| `roadmap.html` 等产物 | 每次运行都变，污染 diff | 本地生成；示例图在 `docs/screenshots/` |

以上都在 `.gitignore` 中，`git status` 不会看到。
