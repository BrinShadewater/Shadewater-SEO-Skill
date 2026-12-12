---
name: seo-article
description: >
  LLM-first article and blog post SEO analysis with keyword extraction,
  content-gap identification, title/meta rewrite suggestions, and paragraph-level
  improvement proposals. Use when user says "article SEO", "optimize this blog
  post", "rewrite meta/title for this article", or "content optimization for a
  post".
---

<!-- Updated: 2026-12-12 -->

# SEO Sub-Skill: Article Analysis

**Trigger**: `seo article <url>`

This sub-skill focuses on deep keyword research and content analysis for a specific article or blog post, leveraging LLM intelligence for natural language optimization rather than rigid rules.

Apply `resources/references/llm-audit-rubric.md` for evidence standards, confidence labels, severity mapping, and report structure.

## Process

### 1. Data Extraction
[The extractor](../../scripts/article_seo.py) counts words and phrases on the page. Treat autocomplete suggestions as research prompts. A single page provides no reference corpus for TF-IDF.

```bash
python <SKILL_DIR>/scripts/article_seo.py <url> --keyword "<optional_target_keyword>" --json
```

### 2. LLM-Driven Analysis
Feed the JSON output from the extractor into your context.

Act as an expert SEO Editor and analyze the extracted data to provide:
1. **Title Tag & Meta Description Optimization**: Suggest high-CTR, keyword-optimized replacements if the current ones are missing or suboptimal.
2. **Content gaps**: Identify a specific unanswered reader question. Show the original paragraph and a supported replacement. Avoid adding keywords for their own sake.
3. **Image SEO**: [Check the image purpose](https://www.w3.org/WAI/tutorials/images/decision-tree/) before suggesting an alternative. Keep an empty alt attribute for a purely decorative image.

### 3. Reporting
Format your generated SEO recommendations clearly using Markdown, ensuring the user receives actionable, copy-pasteable "before and after" examples.
