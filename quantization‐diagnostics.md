本指南用于解释模型量化后的精度退化、异常输出或局部误差。`$quantize-autoeval` 负责首版方案、配对测评和交付门槛。`$quantization-diagnostics` 接续可比测评或探针，定位敏感层与误差来源，再设计下一轮实验。

## 一、适用范围与输入

适用于稠密 Transformer、MoE、递推或混合架构、encoder-decoder、多模态等模型。量化粒度与探针位置以实际模型实现、导出器和推理后端为准。

| 当前阶段 | 需要提供 | 交付结果 |
| --- | --- | --- |
| **从诊断假设开始** | 模型及 revision、当前配置或拟验证的量化路径、目标设备与后端 | 架构和精度适用性、所需的对照配置、最小验证实验 |
| **从已有测评开始** | 同源浮点与量化产物、实际生效配置、AutoEval run ID 或本地报告。可附逐样本结果 | 可比范围、退化任务与样本切片、待验证误差来源、下一轮实验 |
| **从探针开始** | 浮点、仅权重、仅激活、联合伪量化输出。可附同配置真实算子输出、允许的配置改动与试验预算 | 敏感层排名、误差分解、算子一致性检查及消融优先级 |

`$quantize-autoeval` 可先生成配对测评记录并判断业务门槛。诊断时使用这些记录和对应模型产物定位退化来源。[AutoEval 量化调优技能](https://github.com/llauren48/quantization-evaluation-skills/tree/main/skills/quantize-autoeval)

## 二、模型架构与首版量化方案

只需选型及首版方案时，使用 `$quantize-autoeval`。诊断需要还原实际配置或建立对照时，按以下步骤核查。

1. **识别实际计算路径。** 从模型卡、配置、权重索引和对应版本实现核实变体、原始 dtype、共享权重、融合算子、路由与缓存读写。稠密模型检查 QKV、FFN 和输出头，MoE 检查专家覆盖与 fused kernel，encoder-decoder 和多模态模型分别检查各编码分支、投影、跨注意力和任务头。递推模型需要覆盖状态存取、prefill 和 decode。
2. **明确精度约束。** 分别记录权重、激活以及适用的 KV cache、递推状态精度。将 W4A16、W8A8 等规格落实到 INT 或 FP 格式、适用模块、粒度、分组、scale、packing 和累加 dtype。写明允许保留原始精度的模块及覆盖率。质量分数、峰值内存和时延另设验收阈值。
3. **筛选候选配方。** 优先查同模型的官方配方或发布权重，再查同架构或同算子路径的可迁移配方。记录版本、证据级别和迁移条件。依次核对导出格式、运行时加载、真实 kernel 与回退，逐项注明是否验证。
4. **冻结首版配置。** 保存原始权重版本、候选配置、校准数据与采样方法、依赖版本和冒烟命令。校准样本与复测留出样本独立记录。运行条件具备时，检查一次转换、加载和代表性输入的实际执行精度。条件缺失时，给出可行候选、明确阻断项和最小验证动作。

同模型发布产物可以作为首版起点，仍需用目标环境确认生效精度。跨架构参考先核对形状、融合和缓存路径，再进行覆盖核查。[架构与精度选型](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantization-diagnostics/references/architecture-and-precision.md)

## 三、建立可比较的测评

- **固定比较协议。** 分别运行同源浮点基线和首版候选。对齐数据集版本、样本 ID、预处理、生成模板与解码选项、评分器、有效覆盖及部署条件。若同时改了导出图、运行时或计算 dtype，补一组同栈未量化对照。
- **量化退化幅度。** 高分更优的指标用 `FP − 候选` 表示退化，低分更优的指标用 `候选 − FP`。标明单位，例如准确率从 80% 降至 77%，记为退化 3 个百分点。检查主指标、关键切片与噪声区间，并区分服务失败、截断、样本缺失和模型输出退化。
- **定位待测切片。** 对明显掉点的任务，提取同 ID 的失败样本和同切片稳定样本。生成任务可按序列长度或输出类型切片，多模态任务可按输入域或模态组合切片。只有汇总分时，先固定失分任务，再补配对小批测评。

### 从配对验收交接到诊断

先由 `$quantize-autoeval` 冻结 `lite` 或 `full` 样本范围与业务门槛。正式验收使用 `pair.json`，同时记录基线与候选的共同模型 revision、计划及实际加载的权重摘要和格式、校准/调优/独立验收清单，以及两侧精度和性能任务的 run ID 与报告。已确认的单条精度缺测按 `missing` 计入分母。整批任务异常或证据缺失需补证，性能失败请求保留在原窗口。

复算时同时看 `threshold_results`、`threshold_status` 和 `evidence_type`。`pass` 只覆盖已配置门槛。`fail` 表示有超限，`incomplete` 表示存在失败请求、基线吞吐为零或缺少必需观测，`not_assessed` 表示未设门槛。旁证可来自合成 `fixture`，交付验收需要可追溯的 `measurement`，并覆盖全部业务必需门槛。从可比的掉点任务、样本切片或异常算子入手做诊断。[配对记录与复算](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantize-autoeval/references/pair-record.md) · [真实执行与平台操作](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantize-autoeval/references/execution.md)

## 四、分解误差并设计下一轮实验

固定同一层输入、状态、mask 和运算路径，采集四路输出。单因素探针复用候选相应分支的量化参数。以原始浮点为参考，向量差值的关系如下。

| 观测 | 计算 | 排查方向 |
| --- | --- | --- |
| 权重主效应 | `WQ − FP` | 权重粒度、舍入、组大小或敏感模块精度 |
| 激活主效应 | `AQ − FP` | 激活异常通道、缩放策略、粒度和校准覆盖 |
| 联合量化交互 | `WAQ − WQ − AQ + FP` | 用成对或 2×2 实验检查因素交互 |
| 真实算子差异 | `Runtime − WAQ` | 对齐 scale、布局、舍入、累加、融合和回退后，复现第一个分歧点 |

其中 `WQ`、`AQ` 分别只对权重和激活做量化再反量化，`WAQ` 同时应用两路量化。报告各层的相对 L2、绝对 RMS 和 MSE 交叉项。参考能量过小时同时看绝对误差。用局部误差筛选疑似层，再通过同样本的单层量化注入或从父配置单层恢复，确认任务指标是否改善。

每轮固定父配置。优先改变一个有证据且后端支持的因素，记录候选 ID、具体改动、选择依据与复测命令。小样本筛选后，用独立留出集和真实后端验证候选。候选需同时满足目标精度范围、主指标与关键切片、峰值内存和时延约束。达标或预算耗尽时，交付结果及待验证项。[测评与探针协议](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantization-diagnostics/references/protocol.md) · [论文参考](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantization-diagnostics/references/papers.md) · [KDA 与 MXFP 专题](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantization-diagnostics/references/kda-mx.md)

## 五、验收记录

方案和诊断结论使用 Markdown 交付。按导出、后端加载、精度与性能分别记录未运行、待验证、通过或失败。列明已观察现象、依据和下一步实验的验收条件。正式验收保留原始任务引用，分享时使用脱敏结果。[输入与交付约定](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantize-autoeval/references/deliverables.md)

| 记录项 | 建议保留内容 |
| --- | --- |
| 模型与环境 | 模型和权重 revision、设备、驱动、量化工具和后端版本 |
| 方案与实际覆盖 | 基线及父配置 ID、候选配置、模块精度与例外、加载日志和实际 kernel |
| 测评结果 | 样本集版本、有效样本数、指标阈值、AutoEval run ID 或结果路径 |
| 实验结论 | 相对父配置的收益、相对浮点基线的差距、局部误差变化和实际内存与时延 |
| 验证状态 | 已通过的检查、失败原因与尚待执行的复测 |

## 六、安装与复现实例

复制完整技能目录或解压 ZIP 到 Agent 的技能目录，并保留 `references/`、`scripts/` 和 `examples/`。Codex 可以从项目级 `.agents/skills/` 或个人级 `~/.agents/skills/` 加载后使用 `$quantization-diagnostics`。[技能源码](https://github.com/llauren48/quantization-evaluation-skills/tree/main/skills/quantization-diagnostics) · [ZIP 安装包](https://github.com/llauren48/quantization-evaluation-skills/raw/main/packages/quantization-diagnostics.zip)

```text
使用 $quantization-diagnostics，读取 <模型 ID 或目录> 的当前量化配置、浮点与候选测评报告。
先核对可比范围，定位掉点最大的任务和样本切片，并核查涉及的架构和实际精度。
在 4 次试验预算内给出可复现的下一轮实验及验收条件。
```

在 `quantization-diagnostics` 目录用 Python 3.10+ 运行以下合成示例。分析和计划脚本只用标准库。

```bash
python scripts/analyze_probes.py examples/probes.jsonl --output analysis.json
python scripts/plan_experiments.py analysis.json examples/candidates.json --budget 2 --min-relative-l2 0.01 --kernel-gap-tolerance 0.02
```

| 优先级 | 计划 | 诊断证据 |
| --- | --- | --- |
| 1 | 检查 `layers.1.self_attn.o_proj` 的算子一致性 | 真实核相对 `WAQ` 的 L2 差异约 39.0% |
| 2 | 对 `layers.0.mlp.down_proj` 测试 per-token 激活量化 | 激活主效应相对 `FP` 的 L2 约 39.2% |

两条数据使用不同的归一化基准，用于说明实验排序。普通线性层伪量化回放另需 NumPy，部署可行性及任务质量以目标设备和后端的实测为准。
