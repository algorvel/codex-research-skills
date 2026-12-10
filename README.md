# Codex Research Skills

This repository collects two Codex skills for scientific-paper workflows:

- **jspaper2ppt** — creates editable, source-grounded English PowerPoint presentations from research papers.
- **lti** — finds or downloads papers, creates a structured workspace, translates full text into Chinese, and writes a detailed explanation.

## Install

Copy either skill directory into your Codex skills directory (usually `~/.codex/skills/`), preserving its internal files:

```text
~/.codex/skills/jspaper2ppt/
~/.codex/skills/lti/
```

The `lti` skill includes its PDFMathTranslate bridge and the taxonomy helper used by Paperhybrid. Its shared-category integration expects a Paperhybrid project or a reachable Paperhybrid API.
