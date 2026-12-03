# Taskboard

`select(rows, status=None, limit=None)` 先按状态筛选，再按原始顺序取最多 `limit` 行。`None` 表示不限量，`0` 表示零行，调用方传入非负整数。`titles` 返回每行一个标题，原样保留标题的大小写。

在仓库根目录运行 `python3 -m unittest discover -v`。
