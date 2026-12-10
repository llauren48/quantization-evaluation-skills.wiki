quantization-evaluation-skills Wiki 汇总仓库技能的使用流程、可复现实例、评测资料与项目规则。技能源码、安装说明及分发包见 [quantization-evaluation-skills 仓库](https://github.com/llauren48/quantization-evaluation-skills)。

## 模型量化与 AutoEval

| 任务 | 文档入口 |
| --- | --- |
| 给定模型，判断目标精度的可行性并确定首版方案 | [模型架构与首版量化方案](https://github.com/llauren48/quantization-evaluation-skills/wiki/quantization%E2%80%90diagnostics#二模型架构与首版量化方案) |
| 对照原始模型与量化候选，按质量和资源阈值验收 | [quantize-autoeval](https://github.com/llauren48/quantization-evaluation-skills/tree/main/skills/quantize-autoeval) |
| 从测评掉点定位量化误差，设计下一轮实验 | [测评与误差诊断指南](https://github.com/llauren48/quantization-evaluation-skills/wiki/quantization%E2%80%90diagnostics#三建立可比较的测评) |
| 安装与复算两层合成探针 | [quantization-diagnostics 安装与示例](https://github.com/llauren48/quantization-evaluation-skills/wiki/quantization%E2%80%90diagnostics#六安装与复现实例) |

## 项目资料

- [8 份评测报告 · 修改建议汇总（4 个 SKILL）](https://github.com/llauren48/quantization-evaluation-skills/wiki/8-%E4%BB%BD%E8%AF%84%E6%B5%8B%E6%8A%A5%E5%91%8A-%C2%B7-%E4%BF%AE%E6%94%B9%E5%BB%BA%E8%AE%AE%E6%B1%87%E6%80%BB%EF%BC%884-%E4%B8%AA-SKILL%EF%BC%89)
- [规则](https://github.com/llauren48/quantization-evaluation-skills/wiki/rule)
- [SKILL 甄选赛](https://github.com/llauren48/quantization-evaluation-skills/wiki/SKILL%E7%94%84%E9%80%89%E8%B5%9B)
