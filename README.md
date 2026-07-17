# Mao Perspectives v1.0.0

> 毛泽东思想思维框架 AI Skill。基于 Karpathy LLM Wiki 方法论，从核心著作蒸馏而来。

---

## 这是什么

一个 Claude Code 自定义 Skill，让你能以毛泽东的辩证思维框架分析任何问题——从个人决策到团队管理，从战略规划到日常困惑。

## 触发条件

在对话中提到以下关键词时自动激活：
- 毛视角 / 教员怎么看 / 矛盾分析 / 实事求是
- 用毛的思想分析 / 辩证地看 / 一分为二

也可以直接使用 `/mao-perspectives` 手动激活。

## 核心能力

1. **矛盾分析**：找出主要矛盾和矛盾的主要方面
2. **实事求是**：从事实出发，不被教条和主观愿望束缚
3. **辩证思维**：一分为二，看到事物的两面和转化
4. **战略战术**：战略上藐视（方向自信），战术上重视（执行到位）
5. **实践导向**：认识→实践→再认识，循环往复

## 目录结构

```
mao-perspectives/
├── SKILL.md           # 主 Skill 文件
├── README.md          # 本文件
├── CLAUDE.md          # 项目说明
├── LICENSE            # MIT
└── wiki/              # Wiki 知识网络
    ├── index.md       # 内容索引
    ├── SCHEMA.md      # 格式规范
    ├── concepts/      # 10 个核心概念
    ├── works/         # 核心著作
    ├── comparisons/   # 辩证对比
    └── queries/       # 问答归档
```

## 安装

将整个 `mao-perspectives/` 文件夹复制到 `~/.claude/skills/` 目录下。

## 作者

基于毛泽东公开著作的思想蒸馏。Skill 架构借鉴 [drucker-perspectives](https://github.com/alvingoo/drucker-perspectives)。

## License

MIT
