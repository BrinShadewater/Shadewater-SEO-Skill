# Shadewater SEO v0.1.0

**Follow a missing heading from evidence to fix.**

Run a site audit and carry the findings into an HTML dashboard, a Markdown audit, an action plan and handoffs for Claude Code and Codex.

## In this release

- Package the audit skill, specialist references, evidence scripts and report generator.
- Add an offline report demo with an intentionally missing H1 and synthetic performance data.
- Keep the guide and MIT licence in the ZIP and retain the licence in both the PowerShell and Bash installs.

## Try it

Extract `Shadewater-SEO-Skill-v0.1.0.zip` and open a terminal inside `Shadewater-SEO-Skill`.
Use Python 3.11 or newer. Run `python -m pip install requests beautifulsoup4`, then `python examples/run_demo.py --output ../seo-demo`. Open `../seo-demo/SEO-REPORT.html` and follow the missing heading into `../seo-demo/ACTION-PLAN.md`.

## What the checks cover

[Release checks](https://github.com/BrinShadewater/Shadewater-SEO-Skill/actions/workflows/release-checks.yml) run on Windows and Linux with Python 3.11 and 3.12. The regression suite, synthetic report and isolated Codex install run from an extracted ZIP. Windows uses PowerShell and Linux uses Bash.

The demo makes no network requests. Live site access, screenshots and PageSpeed results depend on your environment and the site being audited.

[Full guide](README.md) · [Changelog](CHANGELOG.md) · [MIT licence](LICENSE)
