# 选择主 Playbook

按 Contract 的交付结果、停止点、已有材料和未决事项选择。用户明确指定且与授权目标相容时优先采用。混合任务以一个最终交付目标为主，其余工作作为能力调用；独立目标分开立项或显式交接。技术事实优先定点查证。业务选择若实质改变结果，列出争议点后再问。确认恢复请求指向的运行优先于按新功能立项。

| Playbook | 进入条件与最近邻边界 |
|---|---|
| [feature](playbooks/feature.md) | 新行为的产品语义、多个接口或交付阶段需要设计。已有设计则复用，用户只要设计就在该阶段交付。 |
| [implementation](playbooks/implementation.md) | 行为、范围和检查方式明确的局部变更，即使是新增功能也适用。风险只提高验证深度。 |
| [bug-fix](playbooks/bug-fix.md) | 已有预期被违反，目标包括修复。只调查现象时使用 investigation。 |
| [refactoring](playbooks/refactoring.md) | 保持对外行为并改善实现结构，需要前后等价证据。 |
| [prototype](playbooks/prototype.md) | 要求隔离试验来回答具体技术或交互假设，交付观察和推荐。 |
| [review](playbooks/review.md) | 要独立审查指定 diff 并交付有位置的发现。 |
| [verification](playbooks/verification.md) | 要实际检查一个版本的行为是否满足标准，交付证据和缺口。 |
| [security-audit](playbooks/security-audit.md) | 在指定范围防御性审查代码、权限、依赖、配置和已有防护，交付修复建议。 |
| [investigation](playbooks/investigation.md) | 用户要求解释系统或定位原因，交付有来源的结论，可止于只读调查。 |
| [architecture](playbooks/architecture.md) | 要决定系统边界、数据归属、接口或演进方式，交付方案与取舍。 |
| [technical-evaluation](playbooks/technical-evaluation.md) | 比较多个技术选项是否适合当前约束，交付选择依据。 |
| [perf-issue](playbooks/perf-issue.md) | performance 领域中，要定位并修复具体负载下的性能退化。 |
| [hillclimb](playbooks/hillclimb.md) | performance 领域中，允许围绕指标多轮试验，需固定量法、预算和停止条件。 |
| [eval](playbooks/eval.md) | 评估固定的模型、Prompt、Agent 或工作流候选，交付评分与采用决定。 |
| [release](playbooks/release.md) | 交付就绪判断或发布。准备、外部发布和发布后验证各有不同的停止点及授权。 |
| [migration](playbooks/migration.md) | 迁移数据、接口、框架或基础设施，要核对源与目标以及恢复路径。 |
| [resume](playbooks/resume.md) | 恢复指定中断运行。对账后将后续执行交还原 owner 和原合同。 |

记录选中项、理由、已有材料、影响验证的风险。执行过程中需要评审时调用共享方法 `code-review`；用户独立请求审查时才使用顶层 `review`。
