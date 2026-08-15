# Wiki Schema v2.0.0

Mao Perspectives Wiki 是运行时 Skill 的知识来源，不是运行时提示词本身。它保存概念、著作、对比关系和可追溯引用；方法模块在根目录 `framework/` 与 `lenses/`。

## 实际目录

```text
wiki/
├── index.md
├── SCHEMA.md
├── concepts/      # 10 个核心概念
├── works/         # 深度著作页与关系索引页
├── comparisons/   # 5 组对比页
├── catalogs/      # 选集 4 卷、文集 8 卷目录
└── sources/       # 来源优先级、版本登记与维护队列
```

不设 `wiki/queries/`：问答记录不属于稳定知识库，避免文档宣称一个不存在的目录。

## 页面格式

### 来源状态 Frontmatter

新建或完成实质修改的著作页必须包含：

```yaml
---
source_status: verified | unverified | disputed | bridge
edition: "版本或出版信息；未知时留空"
citation: "卷、页、章节或可复核定位；未知时留空"
quote_status: exact | normalized | paraphrase | none
source_urls:
  - "https://可复核来源"
verified_on: "YYYY-MM-DD"
---
```

- `verified`：版本和定位可复核，可按 `quote_status` 使用引文。
- `unverified`：尚未完成来源核验，只能作线索，不能当作精确原文。
- `disputed`：真实性、作者或文本版本存在争议，不作为核心方法论依据。
- `bridge`：只为补齐关系网络，不提供原文主张。
- 所有著作页都必须有 frontmatter；缺少 `source_status` 或 `quote_status` 时校验失败。
- `verified` 页面必须给出非空 `edition`、`citation`、至少一个 `source_urls` 和 `verified_on`。
- `quote_status: exact` 只用于逐字核对同一版本的引文；正字、简繁、标点或排版经过统一时用 `normalized`；只保留思想概括时用 `paraphrase`。
- `quote_status` 描述的是该著作正文能否被引用。争议页可以引用已核验的旁证，但必须逐条标明旁证来源，不能把旁证文字冒充为目标著作正文。

真实性争议不能只用一个总标签掩盖不同命题。必要时增加可审计的细分字段，例如：

```yaml
source_status: disputed
existence_status: supported
surviving_text_status: unverified
circulated_full_text_status: disputed
```

这表示“作品存在”有证据，不等于“当前流传文本”已经认证。

### 概念页

必须按顺序包含：`定义`、`关键问题`、`著作来源`、`概念演进`、`与其他概念的关系`、`常见误用`、`关键引用`。专门结构可放在“与其他概念的关系”之前。

### 著作页

必须包含：历史背景、核心论点、方法论贡献、关键段落、与其他著作的关系。`bridge` 页面至少包含页面状态、方法论贡献、与其他著作的关系，不得伪造原文摘录。

### 对比页

必须包含：核心区分表、辩证统一、引用。对比不是各打五十大板，应写清适用条件和转化关系。

## 双链约定

- 使用“双中括号 + slug + 竖线 + 显示名”的形式建立 Wiki 双链。
- slug 必须等于目标文件名（不含 `.md`）。
- 每个关系链接附带关系说明。
- 外部方法论用普通 Markdown 链接或纯文本，不伪装成本 Wiki 页面。

## Ingest 工作流

1. 确认版本、出版信息和可复核定位，设置 `source_status` 与 `quote_status`。
2. 阅读并标注原文的历史语境和核心论证。
3. 提取可复用的方法，但区分原文、规范化文本、概括和当代转化。
4. 更新相关概念的来源与演进。
5. 创建或更新著作页，并同步 `index.md`。
6. 在 [[source-index|来源与版本登记]] 中记录已核验项目或维护队列。
7. 检查双链目标、目录计数、来源状态和孤儿页面。

## Lint 规则

- 所有实际 Wiki 双链的目标都存在（代码示例和本 Schema 的说明文字除外）。
- `wiki/index.md` 的目录项与实际目录一致。
- 概念页具备必需区块；著作关系索引页明确状态。
- 不出现 `wiki/queries/`、不存在的示例 slug 或错误转义的 `\|`。
- 引文必须能追溯到页面标注的著作；无法核验时改用概括，不加引号。
- `disputed`、`unverified`、`bridge` 页面不得向运行时提供“已核验原话”。
- `verified` 页面缺少版本、定位、来源链接或核验日期时校验失败。
- 对争议材料，校验存在性、存世文本和流传版本的状态是否分开。
- 《毛泽东选集》四卷目录分别保持 18、40、31、70 篇且编号连续；《毛泽东文集》卷页必须标明是代表性主题索引、不是逐篇完整目录。

## 命名

概念、著作和对比页统一使用英文 kebab-case；卷目录使用 `selected-works-volN.md` 或 `collected-works-volN.md`。
