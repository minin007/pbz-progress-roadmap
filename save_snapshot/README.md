# 存档快照目录

`refresh.py` 会把解密后的存档槽写到这里（`AutoSave0.json`、`__Achievements__.json` 等），
`roadmap.py` 从这里的 `AutoSave0.json` 读进度。

**这个目录里的 JSON 是你自己的游戏数据，已在 `.gitignore` 里排除，不会被提交。**

首次使用：

```bash
python fetch_codec.py   # 取解码器（只需一次）
python refresh.py       # 生成快照
```

如果暂时没有存档，也可以用任意一份同格式的 `AutoSave0.json` 放进来调试渲染逻辑。
