# AIEF · Codex 工程工作流

在 Codex 中打开本项目，输入 `$engineering`，接着用自然语言说明要交付什么。例如：

> $engineering 只读验证 Taskboard 的 select(rows, limit=0) 是否返回零行。请用实际调用给出结论。

> $engineering 让标题导出函数支持命名参数 separator，默认继续用换行连接。请实现并验证已有调用仍然兼容。

以上两个请求以[样例项目](evals/fixtures/taskboard/README.md)为目标。要亲自试跑，先按[评估说明](evals/README.md)建立独立副本。在实际项目中，把示例中的函数和验收要求换成自己的即可。

## 一次任务如何执行

1. **Define**。入口读取目标项目的约定和相关历史，确定工程契约。契约描述目标、范围、需要保留的行为、验收标准与验证方式。
2. **Plan**。按[路由表](skills/engineering/references/routing.md)选择一个主 Playbook，根据已有依据、风险和用户要求的停止点裁剪步骤。边界明确的改动可以用一份简短记录交付。只要求设计时，流程停在设计结果。
3. **Execute**。Controller 在进入步骤时读取绑定的[共享方法](skills/engineering/references/skills.md)。需要时再委派，或调用目标项目已有的测试、类型检查和其他工具。每个步骤给出可以检查的产物。
4. **Accept**。Controller 将实际证据逐项对应到契约，在最终版本上确认结果。项目需要长期保留的决定和结果进入 `docs/engineering/`；跨会话任务的进度保存在 `.aief/runs/`。只读请求直接在回复内交付。

## 从哪里读

| 要了解的内容 | 入口 |
|---|---|
| 用户入口及 Controller 的职责 | [engineering/SKILL.md](skills/engineering/SKILL.md) |
| 17 类请求怎样区分，混合意图如何交接 | [Router 与 Playbook 索引](skills/engineering/references/routing.md) |
| 每一步需要哪些输入、方法、产物和通过条件 | [局部实现配方](skills/engineering/references/playbooks/implementation.md) · [完整功能配方](skills/engineering/references/playbooks/feature.md) |
| 19 个共享 Skill 的文件与职责 | [方法索引](skills/engineering/references/skills.md) |
| 契约、工程约束、验证与恢复 | [契约与计划](skills/engineering/references/contract-plan.md) · [Policy](skills/engineering/references/policies.md) · [验收](skills/engineering/references/acceptance.md) · [恢复](skills/engineering/references/state.md) |
| 核对这版做到了什么 | [首版验收记录](docs/engineering/tasks/aief-skills-v1/record.md) · [评估说明](evals/README.md) |
| 设计依据 | [个人设计思路.md](个人设计思路.md) |

## 在另一个本地项目使用

本仓库通过 `.agents/skills/engineering` 注册项目级入口。共享方法由入口依照配方读取。要让另一个项目独立携带 AIEF，可以在它的 `vendor/aief/` 下放入本包的 `skills/`、`templates/` 和 `policies/` 三个完整目录，然后从那个项目根目录建立相对链接：

```sh
mkdir -p .agents/skills
ln -s ../../vendor/aief/skills/engineering .agents/skills/engineering
```

在 Codex 中打开目标项目并开始新会话，即可显式使用 `$engineering`。定义文件随包读取，任务记录写入本次工作的目标项目。目标项目已有的 AGENTS.md、CI、测试命令和操作授权仍适用。

## 修改框架后如何验证

在本包根目录运行 `python3 evals/check_package.py`，核对入口、路由、Step 绑定和文件引用。如果改了流程行为，再从[请求集](evals/requests.md)挑选受影响的场景，在独立副本中执行，按[评分表](evals/scoring.md)核对工具动作、交付物和证据。

新增一类工程任务时，在路由表补充它与相近类型的区分条件，在同目录的 `playbooks/` 添加配方。先绑定已有共享方法；确需新方法时，再将其加入 `skills/shared/` 和方法索引。同步更新结构检查中的首版清单与步骤数，并加入一对容易混淆的请求，分别验证新旧路由。只改变现有步骤的工作方法时，可以直接修订对应共享 Skill 和受影响的行为用例。
