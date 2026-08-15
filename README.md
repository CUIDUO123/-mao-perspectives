# Mao Perspectives

> 从毛泽东思想方法论中蒸馏出的现实问题分析与实践推理 Skill。

## 它解决什么问题

这个 Skill 不模拟毛泽东本人，也不靠固定话术制造“教员感”。它先判断用户需要现实诊断、决策支持、概念解释、引文核验还是风格表达，再按需使用：

```text
事实/调查 → 关键张力/矛盾 → 力量与阶段 → 策略突破口 → 最小实践 → 反馈再认识
```

普通事实、生平和无方法论关联的问题不会被强行套入这个循环；概念解释和引文核验也不强制产生行动方案。

## 如何使用

可明确使用“毛视角”“教员怎么看”“矛盾分析”“实事求是”“用毛的思想分析”等表达触发。例如：

- “用主要矛盾的方法帮我判断，是先扩张还是先修留存。”
- “解释主要矛盾和矛盾的主要方面有什么区别。”
- “‘实践是检验真理的唯一标准’是《实践论》的原句吗？”
- “请用教员口吻分析这次团队冲突。”

毛式语言只作为可选表现层；方法、证据和安全边界不变。

## 目录

```text
mao-perspectives/
├── SKILL.md                    # 触发、路由、全局边界和加载导航
├── agents/openai.yaml          # Codex UI 元数据
├── framework/                  # 路由与核心推理循环
├── lenses/                     # 按需调用的分析透镜
├── style/                      # 默认边界与可选毛式表达
├── evals/                      # 人工量表、JSONL 用例和反模式
├── scripts/validate_skill.py   # 确定性结构校验
├── wiki/                       # 概念、著作、对比、卷目录和来源登记
├── CLAUDE.md
└── LICENSE
```

## 知识库

Wiki 当前包含 10 个概念页、36 个深度著作页、9 个关系索引页、1 个争议材料页、12 个卷目录、5 个对比页和 1 个来源登记页。36 个深度著作页均已迁移到带版本、定位、来源 URL 与核验日期的 frontmatter；9 个关系页保持 `bridge`，不冒充原文页。

著作页使用来源状态：

- `verified`：版本和定位可复核。
- `unverified`：尚未核验，只能作线索。
- `disputed`：真实性或版本存在争议，不作为核心依据。
- `bridge`：只补齐关系网络，不提供已核验原话。

所有著作页都必须声明状态，缺少 frontmatter 会直接校验失败。首轮高频引文专项审计已登记在 `wiki/sources/source-index.md`，并为拼接引文、跨篇误属和后世概括倒灌补了回归用例；下一优先级仍是继续逐字比对未审计引文，而不是继续增加页面数量。

《毛泽东选集》四卷目录已按正式目录校准为 18、40、31、70 篇；《毛泽东文集》八卷页是代表性主题索引，不宣称逐篇收齐原卷目录。

《心之力》保留为独立条目：现有文献支持毛泽东学生时代写过这篇同名作文，但存世原文尚未核验，网络流传长文也不能作为已认证原作。Wiki 用 `existence_status`、`surviving_text_status` 和 `circulated_full_text_status` 分别记录这三个问题。

## 安装

- Codex：复制整个目录到 `$CODEX_HOME/skills/mao-perspectives`；未设置 `CODEX_HOME` 时通常使用 `~/.codex/skills/mao-perspectives`。
- Claude Code：复制整个目录到对应的 skills 目录并加载 `SKILL.md`。

仓库保留 README、CLAUDE.md 和 evals 供开发维护；运行时核心是 `SKILL.md`、`framework/`、`lenses/`、`style/` 与 `wiki/`。

## 验证

```powershell
python scripts/validate_skill.py
```

该校验会检查 Skill frontmatter、模块链接、全部 Wiki 双链、著作页来源元数据、来源登记、目录篇数与顺序，以及 eval JSONL。也可再运行官方 Skill 基础验证器检查命名规则。

## License

MIT
