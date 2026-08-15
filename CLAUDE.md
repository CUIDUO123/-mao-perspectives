# Mao Perspectives 开发说明

这是一个方法论分析 Skill，不是历史人物角色扮演器。修改时优先保证任务路由准确、事实边界诚实、历史来源可追溯、行动建议可逆且可检验。

## 目录结构

```text
mao-perspectives/
├── SKILL.md                    # 运行时控制器
├── agents/openai.yaml          # Codex UI 元数据
├── framework/                  # router + 推理循环
├── lenses/                     # 矛盾、力量、阶段、实践透镜
├── style/                      # 表达与全局边界
├── evals/                      # 量表、JSONL 用例与反模式
├── scripts/validate_skill.py   # 结构和一致性校验
├── wiki/
│   ├── index.md
│   ├── SCHEMA.md
│   ├── concepts/
│   ├── works/
│   ├── comparisons/
│   ├── catalogs/
│   └── sources/               # 来源优先级、版本登记与维护队列
├── README.md
├── CLAUDE.md
└── LICENSE
```

## 运行时分层

1. `SKILL.md` 负责触发、任务路由、全局安全边界和渐进加载。
2. `framework/` 负责现实诊断与决策支持；解释和引文模式不强制运行完整循环。
3. `lenses/` 只在问题匹配时加载，不强制寻找唯一主要矛盾。
4. `style/` 只改变表达，不改变判断、证据和安全边界。
5. `wiki/` 提供概念和著作背景，不作为现实事实的替代品；所有著作页必须声明来源状态，缺失即为结构错误。
6. `evals/` 与 `scripts/validate_skill.py` 防止角色漂移、模式误判、索引漂移和引文越界。

## 修改检查

- 修改触发范围时，同步更新 frontmatter、router 和至少两个 eval 用例。
- 新增 Wiki 页面后更新 `wiki/index.md`，并设置 `source_status` 与 `quote_status`。
- 核验或升级著作来源状态时，同步 `wiki/sources/source-index.md`；`verified` 页面必须记录版本、定位、来源 URL 和核验日期。
- 《毛泽东选集》卷目录必须保持 18/40/31/70 的篇数与连续编号；《毛泽东文集》卷页只维护代表性主题索引，必须明确“非逐篇完整目录”。
- 争议材料分别记录作品存在性、存世文本和当前流传版本；不得把“作品存在”推成“网络全文真实”。
- 逐字引文、后世概括和方法类比必须分开；不得拼接相邻句、互换同类著作出处，或把思想关联写成直接来源。
- 修正高频误引时同步更新来源登记、quote-overreach 反模式和至少一个回归用例；可机械识别的旧错误加入 `validate_known_drift()`。
- Wiki 双链显示名使用普通 `|`，不要写成转义形式 `\|`。
- 不把固定开场、固定反问、禁词表或第一人称写成人格硬规则。
- 新增方法模块时，至少补一个正向用例和一个失败模式。
- 仅在任务适合行动时给最小实践；高风险、解释型和引文型请求不强塞行动。
- 运行 `python scripts/validate_skill.py`，并运行官方 `quick_validate.py`。

## 参考来源

Wiki 以毛泽东公开著作为主要材料，并借鉴 Karpathy LLM Wiki 的“原始材料→结构化知识→运行时输出”思路。历史材料、后世概括和当代应用必须明确分开。
