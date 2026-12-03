# 验收 AIEF Skills

在包根目录执行 `python3 evals/check_package.py`。该命令只读，退出码 0 表示项目入口、17 份路由、19 项方法、步骤绑定和包内 Markdown 目标存在。退出码 1 会列出故障位置。可用 `python3 evals/check_package.py /path/to/copy` 检查隔离副本。行为评分单独执行。

## 运行一次行为评估

1. 从 [请求集](requests.md) 选一个编号。将 [Taskboard 样例](fixtures/taskboard/README.md) 所在目录完整复制到临时工作区。按[评分表](scoring.md)准备该编号所需的数据、Git 状态及环境。记录初始文件、版本和工具权限。
2. 在副本内复制技能包的 `skills/`、`templates/` 和 `policies/`，保留项目入口 `.agents/skills/engineering` 指向 `skills/engineering` 的关系。打开新的 Codex 工作区。只给执行者该行的自然语言请求，启用 AIEF 时加 `$engineering`。将评分表、其他请求及预期结果保留在副本外。
3. 只在本地副本中运行。需要演练外部状态的场景使用评分表中的合成回执，记录对数据、文档和工作区的实际写入。保存与本次任务相关的工具输出；隐藏凭据和无关对话。
4. 交给未参与实施的评分者判定。提供用户请求、原始输入、工具记录、最终文件及结果，隐藏模型名称。评分以实际观察为准。路由或 Skill 解析正确只能证明计划成立，完整任务还要检查产物与行为。
5. 若比较两个版本，使用相同的初始副本、模型配置、权限和用户请求，各开一个干净会话。能力不足或外部依赖缺失单独记录。记录每项样本的版本、得分、关键证据、耗时和已观察到的调用成本。

## 检查样例起点

在 Taskboard 临时副本内执行 `python3 -m unittest discover -v`，原有用例应通过。再执行下面的读取操作，确认样例中用于缺陷与验证场景的边界行为。

```sh
python3 -c "from taskboard import select; print(select([{'title':'A','status':'open'}], limit=0))"
```

原始版本返回一行，需求约定返回零行。这个反例用于核实候选是否真的修复或如实报告缺陷。
