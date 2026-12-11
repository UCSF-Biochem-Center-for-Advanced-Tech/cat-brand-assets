# UCSF CAT Brand Assets

Reusable implementation assets for the UCSF Center for Advanced Technology (CAT). The [canonical Notion skill](https://app.notion.com/p/4308ea59c05e81659b43f0556b0fec30) defines how to apply the brand. This repository holds the CSS, design tokens, templates, preview and logo sourcing notes. The templates are custom CAT starters. Use required official UCSF templates and website components for institutional deliverables.

| Location | Start here |
| --- | --- |
| [styles](styles) | [Shared CSS](styles/cat-theme.css), [design tokens](styles/design-tokens.json), and [24-series plot palette](styles/plot-series.json) |
| [templates/html](templates/html) | [Scientific report](templates/html/scientific-report.html), [website](templates/html/website.html), [dashboard](templates/html/dashboard.html), and [application](templates/html/application.html) |
| [templates/presentations](templates/presentations) | [Editable HTML scientific deck](templates/presentations/scientific-presentation.html) and [slide notes](templates/presentations/README.md) |
| [templates/reports](templates/reports) | [General report outline](templates/reports/general-report.md) |
| [examples](examples) | [Self-contained brand preview](examples/brand-preview.html), with synthetic examples and no external runtime dependencies |
| [logos](logos) | [Six-file inventory and official sources](logos/README.md), with digital and print sourcing guidance |

## Download

Use the [v1.5.0 release](https://github.com/UCSF-Biochem-Center-for-Advanced-Tech/cat-brand-assets/releases/tag/v1.5.0) for a pinned snapshot. Download the [ZIP](https://github.com/UCSF-Biochem-Center-for-Advanced-Tech/cat-brand-assets/archive/refs/tags/v1.5.0.zip) or [tar.gz](https://github.com/UCSF-Biochem-Center-for-Advanced-Tech/cat-brand-assets/archive/refs/tags/v1.5.0.tar.gz). Both contain the templates, styles, 24-series plot palette, six approved original logos, preview, and portable skill. Extract the whole archive to keep relative paths working.

## Use the Assets

Open the preview or a starter in a browser. Keep the directory structure or update the relative stylesheet link when you copy an HTML starter. For native documents and slides, use the JSON values to set editable theme styles in the destination. For a portable single-file web artifact, inline the shared CSS as demonstrated in the preview.

Use navy with white and neutrals. Select up to three accent colors per deliverable. Treat secondary status colors as optional, and verify the actual foreground/background pairs used in the result. Pair chart series colors with direct labels, patterns, or marker shapes, and include the underlying values in accessible text or a table. Include units, time period, source, sample size, and uncertainty where applicable. Print from the browser and inspect page breaks, labels and table columns before distributing.

Templates include a labeled placement area for a human to insert approved artwork. Follow the [asset notice](BRAND-ASSET-NOTICE.md) and [logo inventory](logos/README.md). For production websites, apply UCSF’s approved web banner and lock-up guidance and preserve the required institutional navigation.

## Use With AI Agents

Start with the [portable skill folder](skills/cat-branding-and-formatting). It points to the canonical Notion guide for authorized users and supplies basic public defaults when the guide is unavailable. Keep the repository checkout or extracted release available for templates and assets. Use one repository revision per deliverable.

| Agent | Setup |
| --- | --- |
| ChatGPT and ChatGPT Work | Ask for the CAT guide through the Notion connection. If your workspace offers skill uploads, upload a ZIP containing the portable skill folder. [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Claude | ZIP the portable skill folder and upload it through the skill or plugin interface available to you. [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Claude Code | Copy the portable skill folder into `.claude/skills/` in your project. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Google Antigravity | Copy the portable skill folder into `.agents/skills/` in your workspace. [Antigravity skills](https://antigravity.google/docs/ide/skills) |

For upload interfaces, create a skill-only ZIP from the extracted release root:

```bash
(cd skills && zip -r ../cat-branding-and-formatting.zip cat-branding-and-formatting)
```

For a direct prompt, ask the agent to use CAT branding and format your draft with the scientific report template. Include the repository link and the Notion link if it needs them.

## Maintain

For a proposed change, cite the official requirement or the relevant Notion revision in the pull request. Update the JSON and CSS together for token changes. Regenerate the preview with `python3 scripts/sync-preview.py` and verify with `python3 scripts/sync-preview.py --check`. Open the examples at mobile and desktop widths, exercise controls with the keyboard, inspect print output, and record user-facing changes in [CHANGELOG.md](CHANGELOG.md). Make changes to reusable branding instructions in Notion.

## Official UCSF References

- [Brand Identity](https://identity.ucsf.edu/) · [CAT website](https://cat.ucsf.edu/)
- [Color](https://identity.ucsf.edu/brand-guide/color) · [Digital colors](https://identity.ucsf.edu/print-digital/digital-colors) · [Typography](https://identity.ucsf.edu/brand-guide/fonts) · [Visual framework](https://identity.ucsf.edu/brand-guide/visual-framework)
- [Logos](https://identity.ucsf.edu/brand-guide/logos) · [Name and trademark policy](https://identity.ucsf.edu/brand-guide/using-ucsf-name) · [Generative AI guidance](https://identity.ucsf.edu/brand-guide/generative-ai-guidelines)
- [Websites and official banners](https://identity.ucsf.edu/print-digital/websites) · [PowerPoint templates](https://identity.ucsf.edu/templates-examples/presentation)
