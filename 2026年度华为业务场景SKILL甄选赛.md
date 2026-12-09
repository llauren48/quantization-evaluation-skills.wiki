四个作品面向研发开放赛道，分别解决数据集接入、技术设计、平台开发和离线发布中的问题。以下源码链接固定到同一[作品版本 9cac432](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32)。现场演示栏列出可复跑的任务及判据，CodeBench 评测报告、研发 Skill 市场地址和量化收益数据待补充。

- [AISBench 文本精度数据集接入](#aisbench-dataset-onboarding)
- [技术详细设计与需求同步](#detailed-design)
- [AutoEval 开发、回归与交接](#develop-autoeval)
- [AutoEval 离线部署、升级与验收](#deploy-autoeval)

## aisbench-dataset-onboarding

### 一、Skill简介

**名称**　AISBench 文本精度数据集接入（`aisbench-dataset-onboarding`）

**简单描述**　将文本问答、数学或选择题数据集接入 AISBench，交付可加载的配置、判分实现和逐样本验收记录。

**关联 PDMC+ 流程**　按业务活动对应测试设计、测试实现与精度验收，正式流程条目待确认。

**上架地址（研发 Skill 市场）**　待补充。当前可从固定版本获取完整技能目录。[作品源码](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/aisbench-dataset-onboarding)

**现场演示方案与预期效果**　给定参考答案 0，分别输入合法预测“0”和非法预测“1/0”。请 Agent 按接入协议设计并执行回归。评委检查两个样本的判定、计分分母和汇总值，尤其关注解析失败是否被误判为答对。

### 二、业务背景

评测框架贡献者在接入新数据集时，需要对照官方协议、框架接口和社区评审意见。同一条数学题即使能运行，也可能因答案抽取、异常处理或选样方式不同而得到不同的分数。难点是从汇总分定位到改变判定的具体样本。

### 三、Skill产生价值

仓库记录了 CMATH 与 SimpleQA Verified 两次接入试点。CMATH 评审暴露了数值解析失败可能与合法零值混淆的问题。此后，技能把“非法预测配合法参考 0”写入回归要求。后续贡献者可以直接用这个反例检查新的判分实现。[CMATH 评审反馈对应的修改](https://github.com/llauren48/LaurenSkills/commit/907f174)

**覆盖范围与推广情况**　适用于输入和输出均为文本的精度任务。换用数据集时，需重新确定 split、提示示例和官方指标。

### 四、Skill构建思路

| 步骤 | 动作 | 调用的资源 |
| --- | --- | --- |
| 确定协议 | 核对数据版本、示例来源、答案格式、指标及失败处理。 | 官方数据卡、评分实现、接入 issue |
| 实现并注册 | 在当前框架中找到相近实现，接入加载器、配置与评分逻辑。 | AISBench 仓库、代码模式参考 |
| 复算与交付 | 比对逐样本结果和汇总，分别记录本地回归与完整 CLI 运行。 | 固定预测、测试日志、验收方法 |

**已有方法与作品贡献**　复用官方评分实现和 AISBench 配置约定。作品把试点评审中的边界条件整理为实现检查和回归样例，并要求对配置变体分别验证。

### 五、Skill管理机制

| 管理项 | 做法 |
| --- | --- |
| 角色分工 | 贡献者提交协议、实现和逐样本结果；评审者检查协议差异并抽样复算。 |
| 质量评估 | 固定样本 ID，核对计划、成功、失败及计分数量；检查重试是否重复计分。 |
| 版本管理 | 以作品的 Git 提交固定技能及配套文件，评测报告登记同一提交。 |
| 知识与环境更新 | 上游评分器、框架注册方式或数据切分变更后，记录新版本，并重跑固定输入的差分用例。 |

### 六、经验总结及建议

为合法零值、解析失败和缺失输出分别保留样本。只比对总分时，两处方向相反的错误可能互相抵消。

### 相关资源

- [实现与边界用例](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/aisbench-dataset-onboarding/references/code-patterns.md)
- [验收与复现方法](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/aisbench-dataset-onboarding/references/acceptance-method.md)

## detailed-design

### 一、Skill简介

**名称**　技术详细设计与需求同步（`detailed-design`）

**简单描述**　依据需求、现有代码与官方资料编写详设，可交付 Word 或飞书文档，并按目标仓库模板创建或更新 Feature Request（FR）。

**关联 PDMC+ 流程**　按业务活动对应需求分析、详细设计与设计评审，正式流程条目待确认。

**上架地址（研发 Skill 市场）**　待补充。当前可从固定版本获取完整技能目录。[作品源码](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/detailed-design)

**现场演示方案与预期效果**　给出一个现有报告接口、一份 FR 草稿和一条新评审意见：“导出需要与查看报告相同的权限。”要求更新 Word 详设与本地 FR 草稿。评委可在两份产物中追踪同一需求，核对权限检查位置、失败响应和验收用例。

### 二、业务背景

设计人员和评审者往往分别在需求单、设计文档和代码仓工作。评审决定调整权限或接口时，一处改动容易遗漏另一处，测试人员也难以判断该按哪份材料验收。难点在于区分现有行为和拟建能力，并把每项变更落到可检查的接口或用例。

### 三、Skill产生价值

从 Word 模板导出，到独立调整现有文档样式，再到详设与 FR 双向核对，仓库保留了可查的演进记录。评审者可以沿需求编号找到对应的设计和测试，并在下轮评审中明确看到还有哪些差异待确认。[Word 样式迭代](https://github.com/llauren48/LaurenSkills/commit/7a6a5d9) · [详设与 FR 对齐规则](https://github.com/llauren48/LaurenSkills/commit/b58ea0f)

**覆盖范围与推广情况**　面向需要技术详设、设计评审或 FR 的研发项目。Word 可在本地生成，飞书和 GitHub 在线写入分别依赖相应授权。

### 四、Skill构建思路

| 步骤 | 动作 | 调用的资源 |
| --- | --- | --- |
| 收集依据 | 读取最新 FR、目标仓库实现和已确认的评审决定。 | 仓库接口、FR 模板、官方协议 |
| 编制详设 | 写清模块职责、接口、异常处理和验收条件，将需求关联到用例。 | DocxXML 模板、需求和测试编号 |
| 生成与核对 | 导出 Word 或更新飞书，按授权同步 FR，逐项回读变更。 | Word 导出脚本、飞书与 GitHub 指引 |

**已有方法与作品贡献**　沿用目标仓库的 FR 模板及已有接口契约。作品提供统一内容源、Word 样式配置，以及详设与 FR 双向检查的方法。

### 五、Skill管理机制

| 管理项 | 做法 |
| --- | --- |
| 角色分工 | 需求方确认范围和争议项；设计者将结论落实到接口与用例；评审者核验文档和实现依据。 |
| 质量评估 | 抽取一条变更，同时检查需求、设计和测试的对应关系；打开导出的 Word 检查章节、表格和链接。 |
| 版本管理 | 以作品的 Git 提交固定技能及配套文件，评测报告登记同一提交。 |
| 知识与环境更新 | 仓库模板或接口变化时以最新内容为依据。增量更新先回读文档，保留人工修改，并记录尚待确认的差异。 |

### 六、经验总结及建议

把一句“增加权限控制”拆成可回答的问题：谁能调用、在哪一层检查、拒绝时返回什么、哪条用例能证明它。

### 相关资源

- [Word 导出与排版](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/detailed-design/references/word.md)
- [FR 工作流](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/detailed-design/references/github-fr.md)

## develop-autoeval

### 一、Skill简介

**名称**　AutoEval 开发、回归与交接（`develop-autoeval`）

**简单描述**　接续 AutoEval 已有分支，定位工作树，按变更范围执行回归，并把实际验证的版本、用户路径和 PR 状态交给下一位开发者。

**关联 PDMC+ 流程**　按业务活动对应软件实现、集成验证与变更交接，正式流程条目待确认。

**上架地址（研发 Skill 市场）**　待补充。当前可从固定版本获取完整技能目录。[作品源码](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/develop-autoeval)

**现场演示方案与预期效果**　在两个本地工作树中准备报告分支和一处无关的未提交修改。要求修复“零分样本在报告中消失”。验收样例包含 0 分、缺测、1 分三条记录；按仅统计有效分数的题设，应得到两个有效样本、均值 0.5，另一工作树的差异应保持一致。

### 二、业务背景

并行开发时，前端、API 和 Worker 可能来自不同分支。即使页面能打开，处理任务的 Worker 也可能运行旧代码。接手者需要知道改了哪个工作树、测试覆盖哪条用户路径，以及证据对应哪个提交。

### 三、Skill产生价值

技能提供了按前端、后端、迁移、报告和调度分别选择回归的指引，还给出了工作树、提交、运行标识和下一步的交接格式。接手者据此可以定位被测版本，复跑同一条用户路径。[开发与交接指引](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/develop-autoeval/SKILL.md)

**覆盖范围与推广情况**　适用于 AutoEval 功能开发、缺陷修复、PR 整理与交接。当前公开材料包括流程与 PR 示例，团队使用规模和交接耗时待采集。

### 四、Skill构建思路

| 步骤 | 动作 | 调用的资源 |
| --- | --- | --- |
| 确认起点 | 核对分支、工作树、HEAD 和已有改动，定位目标 PR。 | Git 工作树、目标分支、PR 差异 |
| 复现与修复 | 先建立能暴露问题的样例，按受影响的模块验证用户行为。 | pytest、前端构建或浏览器检查 |
| 交接版本 | 说明测试对应的提交、结果、尚未覆盖的路径以及 PR 状态。 | 测试记录、中文 PR、交接模板 |

**已有方法与作品贡献**　复用 Git 工作树、项目自身的测试与 PR 机制。作品把 AutoEval 各类改动与相应回归路径对应起来，并规定如何标识被测代码和运行实例。

### 五、Skill管理机制

| 管理项 | 做法 |
| --- | --- |
| 角色分工 | 开发者提供可复现的改动和测试记录；评审者核对范围与证据；接手者用记录中的提交和入口复跑。 |
| 质量评估 | 为报告同时保留零分和缺测样本；跨服务问题核对前端、API、Worker 所用版本及同一任务的运行记录。 |
| 版本管理 | 以作品的 Git 提交固定技能及配套文件，评测报告登记同一提交。 |
| 知识与环境更新 | 数据库迁移、任务队列或前端检查命令变化时，在目标版本复核入口，将新故障补入对应回归项。 |

### 六、经验总结及建议

交接时同时给出提交和用户能观察到的结果。只给分支名，无法判断后续推送前后哪一版做过测试。

### 相关资源

- [PR 标题维护与并发更新处理](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/develop-autoeval/references/pr-titles.md)

## deploy-autoeval

### 一、Skill简介

**名称**　AutoEval 离线部署、升级与验收（`deploy-autoeval`）

**简单描述**　面向 AutoEval 平台维护者，按指定源码制作或校验离线包，在目标环境部署或升级，并沿任务、样本和报告核对结果。

**关联 PDMC+ 流程**　按业务活动对应版本发布、部署验证与运行维护，正式流程条目待确认。

**上架地址（研发 Skill 市场）**　待补充。当前可从固定版本获取完整技能目录。[作品源码](https://github.com/llauren48/LaurenSkills/tree/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval)

**现场演示方案与预期效果**　准备指定提交的完整离线包与配套下载包，先校验原件，再改动完整包副本的一处内容并重复校验。评委对照两次退出状态和输出，检查工具能否在执行迁移前识别文件与清单不一致。

### 二、业务背景

内网升级需要同时管理应用镜像、前端、数据库迁移和测评资源。服务启动后，旧 Worker、缺失的对象或错误的执行架构仍可能使任务没有样本或报告。维护者需要区分故障发生在发布包、运行环境还是测评任务。

### 三、Skill产生价值

发布校验脚本将源码提交、镜像架构、文件长度和 SHA-256 放在同一套检查中。历史升级记录还保留了指定版本的原生 Pier 单题结果：23 项测试通过 12 项，reward 为 0。这个结果用于演示如何回查被测任务的产物；平台报告另按运行标识验收。[发布校验脚本](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval/scripts/verify_platform_release.py) · [历史升级与验收记录](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval/references/new-environment-upgrade.md)

**覆盖范围与推广情况**　覆盖 Linux 内网单机、Windows 本地开发及跨环境离线升级。真实测评另需可用的模型、数据与执行节点。

### 四、Skill构建思路

| 步骤 | 动作 | 调用的资源 |
| --- | --- | --- |
| 校验发布物 | 核对指定源码、配套下载包、完整 ZIP、镜像架构和摘要。 | 发布清单、离线校验脚本 |
| 准备或升级环境 | 确认目标实例、数据库版本、备份与恢复位置，再按版本执行部署。 | 环境手册、迁移记录、备份 |
| 沿任务验收 | 核对 Worker 预检，用同一任务标识串联分发、样本和报告。 | 任务记录、对象存储、报告页 |

**已有方法与作品贡献**　复用 Git、容器镜像和数据库迁移机制。作品实现了配套发布包校验，并整理了跨环境资源准备、原生执行和平台报告的独立验收路径。

### 五、Skill管理机制

| 管理项 | 做法 |
| --- | --- |
| 角色分工 | 发布者提供版本与包清单；环境维护者核对备份、迁移和恢复条件；测评使用者从任务入口核验样本和报告。 |
| 质量评估 | 先离线校验包，再验证目标环境；分别记录固定产物验收、真实模型运行和报告回读的结果。 |
| 版本管理 | 以作品的 Git 提交固定技能及配套文件，评测报告登记同一提交。 |
| 知识与环境更新 | 源码版本、镜像架构、数据库 revision 或资源清单发生变化后，重新校验包，并复验受影响的任务路径。 |

### 六、经验总结及建议

将验收结论写到具体层级。镜像能启动、Worker 能接单、样本已评分和报告可回读，各自需要对应的证据。

### 相关资源

- [平台发布与离线升级](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval/references/platform-release.md)
- [验收与恢复](https://github.com/llauren48/LaurenSkills/blob/9cac432f67e0a118e8c421ca6b2b0b9c16087a32/skills/deploy-autoeval/references/acceptance-recovery.md)

[甄选赛规则](https://github.com/llauren48/LaurenSkills/wiki/rule)
