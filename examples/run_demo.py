"""Build a sample dashboard and handoffs from invented evidence, entirely offline."""

import argparse
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import generate_report as report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="New directory for the demo files")
    args = parser.parse_args()
    if args.output:
        base = args.output.resolve()
        base.mkdir(parents=True, exist_ok=False)
    else:
        base = Path(tempfile.mkdtemp(prefix="seo-demo-"))

    data = {
        "url": "https://demo.example/",
        "domain": "demo.example",
        "timestamp": "2026-01-01T12:00:00",
        "environment": {"primary": "Static"},
        "environment_fixes": [],
        "sections": {
            "onpage": {
                "title": "", "meta_description": "", "h1": [],
                "canonical": "", "images": [],
            },
            "internal_links": {"orphan_candidates": ["/menu"]},
            "broken_links": {"summary": {"broken": 2}},
            "pagespeed": {"performance_score": 42},
            "readability": {"flesch_reading_ease": 37.1, "avg_sentence_length": 16.5},
        },
    }
    scores = report.calculate_overall_score(data)
    dashboard = base / "SEO-REPORT.html"
    audit = base / "FULL-AUDIT-REPORT.md"
    plan = base / "ACTION-PLAN.md"
    claude = base / "CLAUDE-HANDOFF.md"
    codex = base / "CODEX-HANDOFF.md"
    html = report.generate_html(data, scores)
    dashboard.write_text(html, encoding="utf-8")
    report.write_markdown_artifacts(
        data=data, scores=scores, findings_bundle=report.build_report_findings(data),
        audit_report_path=audit, action_plan_path=plan, html_report_path=dashboard,
        claude_handoff_path=claude, codex_handoff_path=codex,
    )
    if "Shadewater SEO Report" not in html or "Primary H1 is missing" not in audit.read_text("utf-8"):
        raise RuntimeError("Expected the dashboard and the missing H1 finding")
    for path in (plan, claude, codex):
        if not path.read_text("utf-8").strip():
            raise RuntimeError(f"Empty report file: {path.name}")
    print(f"Offline demo with synthetic evidence. Open {dashboard}")
    print("Look for the missing H1 in FULL-AUDIT-REPORT.md, then open ACTION-PLAN.md.")


if __name__ == "__main__":
    main()
