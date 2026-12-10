# 模型量化与测评一体化 Skill 集合

先用 `$quantize-autoeval` 选择量化方案，在相同的样本与负载条件下验收浮点基线和量化候选。遇到可比的精度退化或异常输出时，将配对记录和实际配置交给 `$quantization-diagnostics`，定位误差并设计下一轮实验。

## 任务入口

| 任务 | 技能与操作文档 |
| --- | --- |
| 为目标设备选择首版量化方案，比较精度、吞吐、时延和峰值内存 | [quantize-autoeval](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantize-autoeval/SKILL.md) · [配对记录](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantize-autoeval/references/pair-record.md) |
| 从测评掉点定位敏感层、权重/激活误差或算子差异，安排消融 | [quantization-diagnostics](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantization-diagnostics/SKILL.md) · [诊断与实验指南](https://github.com/llauren48/quantization-evaluation-skills/wiki/quantization%E2%80%90diagnostics) |
| 将业务文本测评数据接入 AISBench，明确样本与评分规则 | [aisbench-dataset-onboarding](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/aisbench-dataset-onboarding/SKILL.md) |
| 编写技术详设、对齐功能需求与验收条件 | [detailed-design](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/detailed-design/SKILL.md) |
| 开发 AutoEval 功能、回归并交接被测版本 | [develop-autoeval](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/develop-autoeval/SKILL.md) |
| 安装、升级或恢复 AutoEval 平台，验证服务和报告 | [deploy-autoeval](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/deploy-autoeval/SKILL.md) |

## 安装与快速验证

主分支提供六个技能的 1.0.0 版及各自同名 ZIP。复制完整技能目录或解压对应 ZIP。Codex 项目级目录为 `.agents/skills/<技能名>/`。[安装说明](https://github.com/llauren48/quantization-evaluation-skills#readme) · [六个 ZIP 安装包](https://github.com/llauren48/quantization-evaluation-skills/tree/main/packages)

在仓库根目录用 Python 3.9+ 运行配对示例：

```bash
python skills/quantize-autoeval/scripts/compare_pair.py skills/quantize-autoeval/examples/pair.json
```

这是合成 `fixture`，范围为 `lite`。两侧正确率均为 75%，吞吐为基线的 1.25 倍，TTFT P50 从 64 ms 降到 50 ms。`pass` 表示示例中已设置的门槛均通过。真实验收需查回原始运行、报告和加载证据，并逐项核对全部业务必需门槛。逐层诊断和下一轮实验的离线命令见 [诊断复现实例](https://github.com/llauren48/quantization-evaluation-skills/wiki/quantization%E2%80%90diagnostics#六安装与复现实例)。[输入与交付约定](https://github.com/llauren48/quantization-evaluation-skills/blob/main/skills/quantize-autoeval/references/deliverables.md)

## 项目资料

- [8 份评测报告 · 修改建议汇总（4 个 SKILL）](https://github.com/llauren48/quantization-evaluation-skills/wiki/8-%E4%BB%BD%E8%AF%84%E6%B5%8B%E6%8A%A5%E5%91%8A-%C2%B7-%E4%BF%AE%E6%94%B9%E5%BB%BA%E8%AE%AE%E6%B1%87%E6%80%BB%EF%BC%884-%E4%B8%AA-SKILL%EF%BC%89)
- [规则](https://github.com/llauren48/quantization-evaluation-skills/wiki/rule)
- [SKILL 甄选赛](https://github.com/llauren48/quantization-evaluation-skills/wiki/SKILL%E7%94%84%E9%80%89%E8%B5%9B)
