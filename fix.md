deploy-autoeval

低  F1  D8, D9 部分脚本调用路径依赖目标仓库中的 .skills 目录，若包被单独复制可能降低直接可执行性。
证据：references/evaluation-bootstrap.md L150-L165：脚本路径使用 $REPO/.skills/deploy-autoeval/scripts，依赖外部仓库目录约定。
低  F2  D5 跨手册脚本引用使用相对路径，读者需先确认当前 Skill 根目录，加载边界可更明确。
证据：references/deepswe-pier-x86.md L150-L165：引用 ../scripts/pier_x86_lite/local_pier_agent.py 和 worker.py，使用相对包外路径表达。
改进项 
在 SKILL.md 或相关手册中补充包内 scripts/ 的绝对/相对根目录约定，避免依赖 $REPO/.skills 路径。
关联： finding F1  
将 ../scripts 等跨手册脚本引用统一为从 Skill 根目录出发的路径，并说明何时加载对应脚本。
关联： finding F2

develop-autoeval

问题 
中  F1  D6, D8 外部部署手册缺失时的回退仍依赖环境负责人，缺少更明确的最低可交付检查清单或升级模板。
证据：SKILL.md L52-L52：部署、升级或环境验收时才查找 ../deploy-autoeval/SKILL.md，文件不可读时回读镜像摘要、提交和数据库 revision。
低  F2  D7, D8 高密度表格可能增加快速定位成本，可将高频失败定位拆成短列表或按需 reference。
证据：SKILL.md L17-L31：实现与验证表格中每行同时包含实施、验证和失败定位，信息密度较高。
改进项 
为部署手册不可读场景补充最低可交付检查清单，包括镜像摘要、提交、数据库 revision、用户路径和未验证项。
关联： finding F1  
将实现与验证表中的失败定位拆成更短的独立条目，便于 agent 在失败时快速选择下一步。
关联： finding F2    