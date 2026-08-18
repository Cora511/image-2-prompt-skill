---
name: gpt-image-2-prompt
description: Generate, rewrite, and retrieve structured prompts for GPT Image 2 from a local case index. Use when the user asks for e-commerce product images, advertising storyboards, posters, infographics, character consistency, image editing, multi-panel layouts, or other detailed image-generation prompts.
---

# GPT Image 2 Prompt Skill

Use this skill to turn a natural-language image brief into a production-ready GPT Image 2 prompt. Treat the upstream Awesome GPT Image 2 collection as a pattern library: retrieve similar cases, extract their structure, then write an original prompt for the user's subject rather than copying a case verbatim.

## Workflow

1. Identify the task: e-commerce image, storyboard, poster, infographic, portrait, character sheet, product visualization, or edit.
2. Extract the brief into subject, purpose, aspect ratio, number of panels/shots, composition, camera, lighting, materials, typography, language, brand constraints, and must-not-change elements.
3. Search the local case index with `scripts/search_prompts.py` when the request is specific or when a reusable pattern would improve the result. Prefer the same use case, then the same visual structure, then the same style.
4. Combine the retrieved pattern with the user's facts. Never inherit example brand names, people, logos, prices, claims, or copyrighted characters unless the user explicitly requests them.
5. Write a single self-contained prompt. Use explicit counts, positions, relationships, text strings, and negative constraints. For edits, state what must remain unchanged.
6. Return the final prompt first, followed by a short parameter list and any assumptions. Keep the prompt in the user's requested language; provide an English version when useful for image workflows.

## E-commerce images

For a product or commercial image, specify:

- product identity, exact count, shape, material, finish, color, and branding;
- camera angle, lens feel, distance, crop, aspect ratio, and product placement;
- surface, background, shadows, reflections, key/fill/rim lighting, and color palette;
- text zones, exact copy, font direction, hierarchy, and safe whitespace;
- what must not be added, duplicated, distorted, or moved.

For a main image, prioritize product recognition and clean negative space. For a detail page, propose a coherent panel or image set and keep product geometry and brand styling consistent across panels.

## Storyboards and multi-panel images

For a storyboard, define the number of panels and reading direction first. Give every panel a shot number, shot size, camera angle, action, character pose, expression, setting, lighting, dialogue or caption, and transition intent. Add a global continuity block covering character appearance, wardrobe, props, palette, time of day, and environment. State exact panel labels or dialogue when text is required.

## Retrieval guidance

The catalog in `references/prompt-catalog.json` contains distilled patterns, not a dump of all upstream prompts. Search it with:

```powershell
python scripts/search_prompts.py "电商 主图 产品 文案" --top 5
python scripts/search_prompts.py "广告 分镜 连续镜头" --category storyboard --top 5
```

If the local catalog has no strong match, use the pattern families in the catalog and reason from the brief. Do not claim that a prompt was retrieved from the full upstream collection unless the corresponding record is present locally.

## Attribution and originality

The upstream repository is licensed CC BY 4.0. When distributing substantial adapted material, preserve attribution and link to the license. Prefer original synthesis from patterns and cite the source in project documentation or output metadata when appropriate. This skill is not a guarantee of trademark, publicity, privacy, or other third-party rights.

## Output format

Use this compact order unless the user asks for another format:

1. `最终提示词`
2. `可替换参数` — subject, product, copy, colors, ratio, shot count, or other variables
3. `生成注意事项` — only the most important assumptions or risks

Do not add generic negative prompts when precise positive constraints and explicit exclusions are clearer.
