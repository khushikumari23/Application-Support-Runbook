import csv
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "common_support_issues.csv"
REPORT_PATH = BASE_DIR / "reports" / "kb_gap_analysis.txt"


def load_rows():
    with DATA_PATH.open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def main():
    rows = load_rows()
    total_articles = len(rows)
    status_counts = Counter(row["KB Status"] for row in rows)
    priority_counts = Counter(row["Priority"] for row in rows)
    draft_high_priority = [
        row for row in rows
        if row["KB Status"] == "Draft" and row["Priority"] in {"High", "Critical"}
    ]

    lines = [
        "Application Support KB Gap Analysis",
        "",
        f"Total KB articles: {total_articles}",
        f"Published articles: {status_counts.get('Published', 0)}",
        f"Draft articles: {status_counts.get('Draft', 0)}",
        "",
        "Priority split:"
    ]

    for priority, count in priority_counts.most_common():
        lines.append(f"- {priority}: {count}")

    lines.append("")
    lines.append("High-priority draft articles to complete first:")
    for row in draft_high_priority:
        lines.append(f"- {row['Issue ID']} | {row['Issue Category']} | {row['Escalation Team']}")

    lines.append("")
    lines.append("Recommendation: Publish KB articles for high-priority repeat issues and review RCA owners weekly.")

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Report generated at {REPORT_PATH}")


if __name__ == "__main__":
    main()
