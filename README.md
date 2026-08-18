# GPT Image 2 Prompt Skill

一个用于 Codex 的 GPT Image 2 提示词 Skill。它会根据自然语言需求，检索本地案例索引，生成适合 GPT Image 2 的结构化提示词，重点支持电商图片和分镜图。

## 能做什么

- 电商主图、详情页、产品广告图
- 产品爆炸图、卖点信息图、包装展示图
- 产品广告分镜、产品演示分镜
- 电影感叙事分镜、竖版短视频分镜
- 海报、排版图、角色一致性和局部图片编辑
- 中文需求转为中文或英文 GPT Image 2 提示词

Skill 会把案例中的结构提炼出来，再结合用户需求原创生成提示词，不直接复制示例中的品牌、人物、价格或文案。

## 安装到 Codex

本仓库根目录就是 Skill 目录，包含 `SKILL.md`、`agents/`、`references/` 和 `scripts/`。

### 方式一：通过 Skill 安装器

```bash
python install-skill-from-github.py \
  --repo Cora511/image-2-prompt-skill \
  --path . \
  --ref main
```

如果安装器不接受 `--path .`，可以将本仓库克隆后，把仓库根目录复制为：

```text
~/.codex/skills/gpt-image-2-prompt/
```

### 方式二：手动克隆

```bash
git clone https://github.com/Cora511/image-2-prompt-skill.git
```

然后将仓库根目录放入 Codex 的技能目录。

## 使用示例

安装后可以直接对 Codex 说：

```text
帮我写一张护肤品电商主图提示词，4:5 竖版，产品居中，左侧留中文文案区，风格高级简洁。
```

```text
帮我写一个 6 镜头的咖啡产品广告分镜提示词，要求产品、人物和场景在镜头之间保持一致。
```

## 本地案例检索

```bash
python scripts/search_prompts.py "电商 主图 产品 文案" --category ecommerce --top 5
python scripts/search_prompts.py "广告 分镜 连续镜头" --category storyboard --top 5
```

索引位于 `references/prompt-catalog.json`，包含从 Awesome GPT Image 2 提示词库提炼的结构化模式，重点覆盖电商和分镜场景。

## 目录结构

```text
.
├── SKILL.md
├── agents/openai.yaml
├── references/prompt-catalog.json
└── scripts/search_prompts.py
```

## 来源与授权

案例结构参考 [YouMind OpenLab 的 awesome-gpt-image-2](https://github.com/YouMind-OpenLab/awesome-gpt-image-2)。上游仓库采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权。本项目使用提炼后的结构模式进行原创生成；如分发实质性改编内容，请保留来源和许可证信息。

## English

This Codex skill generates structured GPT Image 2 prompts from natural-language briefs. It supports e-commerce images, product campaigns, storyboards, posters, infographics, character consistency, and constrained image edits. It uses a local case index to retrieve patterns and creates original prompts for the user's subject.
