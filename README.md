# pairwise-rally-pacenote-reset

## 领域

游戏、图形与多媒体

## 主题

拉力赛领航路书与赛段重置

## 说明

路书距离重采样、赛段状态完全快照、里程融合失效检测。

初始状态下 `game/rally.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
