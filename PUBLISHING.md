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

## 仓库里刻意不含的内容

| 内容 | 原因 | 使用者怎么得到 |
|---|---|---|
| `save_snapshot/*.json` | 个人游戏存档数据 | 跑 `refresh.py` 生成自己的 |
| `pbz_codec.dll` | 第三方二进制，不代发 | 跑 `fetch_codec.py` 自动获取 |
| `roadmap.html` 等产物 | 每次运行都变，污染 diff | 本地生成；示例图在 `docs/screenshots/` |

以上都在 `.gitignore` 中，`git status` 不会看到。
