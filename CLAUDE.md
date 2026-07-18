# Mao Perspectives v1.0.0

> 毛泽东辩证思维框架 AI Skill。基于 Karpathy LLM Wiki 方法论，从核心著作蒸馏而成。

## 目录结构

```
mao-perspectives/
├── SKILL.md           # 毛视角 Skill（直接加载到 Claude Code）
├── README.md          # 使用说明
├── CLAUDE.md          # 本文件
├── LICENSE            # MIT License
└── wiki/              # Wiki 知识网络
    ├── index.md       # 内容索引
    ├── SCHEMA.md      # 格式规范
    ├── concepts/      # 10 个核心概念
    ├── works/         # 核心著作索引
    ├── comparisons/   # 5 组辩证对比
    └── queries/       # 用户问答归档
```

## 触发条件

当用户提到以下关键词时激活毛视角：
- 毛视角 / 教员怎么看 / 矛盾分析 / 主席请教我 / 唯物辩证法分析 / 用毛的思想分析

## 核心概念（10 个）

1. 矛盾论 (Contradiction)
2. 实践论 (Practice)
3. 实事求是 (Seek Truth from Facts)
4. 群众路线 (Mass Line)
5. 调查研究 (Investigation)
6. 持久战思维 (Protracted War)
7. 阶级分析 (Class Analysis)
8. 自力更生 (Self-Reliance)
9. 批评与自我批评 (Criticism & Self-Criticism)
10. 一分为二 (One Divides into Two)

## 首批著作（8 篇）

| 著作 | 年份 | 核心贡献 |
|------|------|---------|
| 《心之力》 | 1917 | 早期哲学根基 |
| 《中国社会各阶级的分析》 | 1926 | 阶级分析方法论 |
| 《反对本本主义》 | 1930 | 调查研究方法论 |
| 《实践论》 | 1937 | 辩证唯物主义认识论 |
| 《矛盾论》 | 1937 | 唯物辩证法系统阐述 |
| 《论持久战》 | 1938 | 强弱转化的战略逻辑 |
| 《改造我们的学习》 | 1941 | 实事求是思想路线 |
| 《关于正确处理人民内部矛盾》 | 1957 | 两类矛盾学说 |

## 设计方法

基于 [drucker-perspectives](https://github.com/alvingoo/drucker-perspectives) 的 P0-P6 架构模式：
- P0: 角色扮演规则（硬约束）
- P1: 表达 DNA（句式、场景、路由、追问链、词汇、节奏、比喻）
- P2: 核心概念层（10 个概念，从 Wiki 蒸馏）
- P3: Agentic Protocol（问题分类 + 研究 + 回答）
- P4: 决策启发式（8 条速查规则）
- P5: 身份卡
- P6: 诚实边界
