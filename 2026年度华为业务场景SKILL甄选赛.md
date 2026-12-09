## 一、Skill简介

**开放赛道方向**　研发测试与质量验证 · 大模型量化测评一体化

**作品名称**　从测评需求到可复算报告：大模型量化测评一体化 Skill 集合

**报名简介**　面向模型测评工程师和评测平台研发团队，这套 Skill 集合用于把一项新的文本精度测评需求交付为可运行、可复核的 AutoEval 测评任务。四个 Skill 按需承担协议设计、AISBench 数据集接入、AutoEval 平台适配和部署验收。贯穿交付的是同一份评分约定：测哪些样本、怎样判分、失败如何计入、报告如何复算。

**关联 PDMC+ 流程**　按业务活动对应测试需求分析、测试设计与实现、集成验证、发布验收。正式流程条目待确认。

**上架地址（研发 Skill 市场）**　集合包含以下四个 Skill，链接均指向 0.0.1 版本。请在可访问研发 Skill 市场的环境中打开。

- [detailed-design](https://agent.huawei.com/ai/skills/detailed-design?publisherId=2130198000962162689&version=0.0.1)
- [aisbench-dataset-onboarding](https://agent.huawei.com/ai/skills/aisbench-dataset-onboarding?publisherId=2130198000962162689&version=0.0.1)
- [develop-autoeval](https://agent.huawei.com/ai/skills/develop-autoeval?publisherId=2130198000962162689&version=0.0.1)
- [deploy-autoeval](https://agent.huawei.com/ai/skills/deploy-autoeval?publisherId=2130198000962162689&version=0.0.1)

**现场演示**　给评委一份六题的文本问答测评需求，请他们先算出预期准确率，再用同一份样例核对平台报告。以下为演示设计及预期判据，正式运行记录待补充。

## 二、业务背景

评测团队要在 AutoEval 上线一套文本问答基准。需求方关心“这个模型答对了多少题”，数据集开发者需要确定答案抽取和判分规则，平台开发者需要决定哪些结果进入分母，部署人员则要确认内网 Worker 加载了本轮版本。只要其中一处把无输出的样本过滤掉，同一次运行就可能出现两个准确率。

这套作品围绕一个交付问题展开：**一项新测评从需求进入平台后，评审者能否用当时的协议、版本和逐样本结果，独立算出报告上的分数？** 当前案例聚焦文本精度测评，以 AISBench 为数据集接入框架、AutoEval 为任务与报告平台。

## 三、Skill产生价值

**减少评分口径返工。** 在开发前写清分子、分母和异常样本的处理方式。数据集回归与平台报告共用样例，评审者能定位差异发生在答案抽取、单题判分还是汇总。CMATH 接入评审曾发现，数值解析失败可能与合法零值混淆。相关修改已把“非法预测配参考答案 0”纳入回归要求。[CMATH 评审反馈对应的提交](https://github.com/llauren48/LaurenSkills/commit/907f174)

**让结论可以复核。** 需求与详设对齐、逐样本复算、发布包校验和任务回读分别有仓库材料可查。这些材料说明各环节采用的方法。整套作品在同一任务上的完成率、节省工时和用户反馈，待配对试验及实际使用记录补充。[需求与详设对齐](https://github.com/llauren48/LaurenSkills/commit/b58ea0f) · [逐样本验收方法](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/aisbench-dataset-onboarding/references/acceptance-method.md) · [平台升级与验收案例](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval/references/new-environment-upgrade.md)

**业务效果的测量方法**　让同一模型在相同仓库、输入与权限下，分别使用和不使用这套集合完成同一批接入任务。记录通过全部交付判据的任务数与总数、每次任务耗时、人工纠正评分口径的次数及工具调用成本。模型答题准确率用于核验报告计算；作品成效用任务交付结果衡量。

## 四、Skill构建思路

每个阶段都向下一阶段交付一件可检查的产物。已有协议和平台能力可直接复用，仅在存在适配缺口时进入相应的开发环节。

| 业务环节 | 使用的 Skill | 交给下一环节的产物 | 接收时核对什么 |
| --- | --- | --- | --- |
| 确定测评口径 | [detailed-design](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/detailed-design) | 经需求方确认的协议与验收用例 | 数据版本、样本范围、计分分母、异常处理和预期结果都有明确定义 |
| 接入数据与判分 | [aisbench-dataset-onboarding](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/aisbench-dataset-onboarding) | 已注册的数据集配置、判分实现及固定输入的逐样本结果 | 样本 ID 齐全，合法零值与解析失败有独立用例，按明细复算得到预期值 |
| 适配任务与报告 | [develop-autoeval](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/develop-autoeval) | 固定提交的任务或报告改动、测试记录；已有能力满足时提供验证记录 | 平台采用同一协议，缺测、零分和重试在样本明细与汇总中遵循同一规则 |
| 部署并验收 | [deploy-autoeval](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval) | 运行版本、任务标识、样本明细及报告 | 从用户入口找到本次任务，核对运行版本，按任务标识回读同一批样本和报告 |

### 贯穿演示：六道题为什么是 4/6？

给定六个唯一的测试样本和固定预测。按本题协议，准确率分母为全部六个样本，无输出计错并在明细标记。固定预测用于让评委在没有模型波动的情况下复核计分过程。

| 样本 | 固定结果 | 预期处理 |
| --- | --- | --- |
| Q1–Q3 | 三条预测均匹配各自参考答案 | 共计三条正确 |
| Q4 | 参考答案为 0，预测为合法数值 0 | 计一条正确 |
| Q5 | 参考答案为 0，预测为无法解析的数值表达式 | 计错并记录解析失败 |
| Q6 | 无输出 | 计错并记录缺测，保留在分母中 |

评委先在详设中找到 Q5、Q6 的约定，再对照 AISBench 的六条结果，最后从 AutoEval 的同一任务打开样本和报告。通过条件是六个 ID 各出现一次、四条正确、报告显示 **4/6（约 66.67%）**，且能查到本轮版本。如果报告显示 4/5，可先检查 Q6 在进入汇总前是否被过滤；若为 5/6，则回查 Q5 的解析记录。真实模型推理另行保留模型版本、请求与预测记录。

## 五、Skill管理机制

| 管理项 | 做法 |
| --- | --- |
| 角色分工 | 需求方确认指标，数据集开发者交付样本和判分依据，平台研发核对任务与报告，环境维护者记录实际部署版本。各角色以同一组样本 ID 交接。 |
| 自建评测集 | 触发题检查能否按任务选择合适的 Skill，例如“增加文本基准”与“校验现成发布包”应进入不同环节。行为题覆盖协议变更、解析失败、分母偏差和版本不一致，另设贯穿四个环节的完整任务。 |
| 质量与成本 | 每道行为题固定输入和期望产物，评分时检查可打开的文档、可执行的配置或实际运行记录。保存失败样例、人工介入次数、耗时和 Token 消耗。 |
| 版本与回归 | 为每轮评测登记集合提交、数据版本、目标平台提交和运行环境。修改协议或代码后回归受影响的环节，再复跑贯穿任务。 |
| 赛事证据 | 使用同一参评版本登记 CodeBench 安全扫描、触发和行为评测报告。当前正式报告链接与整套作品的对照实测数据待补充。 |

## 六、经验总结及建议

把最容易改变结论的样本放在演示里。一条合法的零值、一条解析失败和一条缺测，就能检验设计文档、评分代码和平台汇总是否遵守同一个约定。

验收时请接手者从报告反查一次。如果他能找到这次运行的版本和全部样本，解释每条记录为什么进入分子或分母，并独立复算出相同结果，这项测评才具备可交接的证据。

## 相关资源

- [四个 Skill 的固定版本源码](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills)
- [AutoEval 平台发布与离线升级](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval/references/platform-release.md)
- [开放赛道评审与材料要求](https://github.com/llauren48/LaurenSkills/wiki/rule)
