"""演示用：无测试覆盖的模块，用于触发覆盖率门禁失败（演示后删除）。"""


def build_summary(rows: list[dict], title: str) -> dict:
    total = len(rows)
    by_org: dict[str, int] = {}
    for row in rows:
        org = row.get("org_id", "")
        by_org[org] = by_org.get(org, 0) + 1
    largest = max(by_org.items(), key=lambda kv: kv[1]) if by_org else ("", 0)
    return {
        "title": title,
        "total": total,
        "orgs": len(by_org),
        "largest_org": largest[0],
        "largest_count": largest[1],
        "ratio": (largest[1] / total) if total else 0.0,
    }


def format_brief(summary: dict) -> str:
    return (
        f"{summary['title']}: {summary['total']} rows, "
        f"{summary['orgs']} orgs, top {summary['largest_org']} "
        f"{summary['largest_count']}"
    )
