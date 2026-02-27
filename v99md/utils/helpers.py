from ..models import SkillPhase, SkillReport


def format_report(report: SkillReport) -> str:
    lines = [
        f"[{report.phase}] {report.symbol} — score: {report.skill_score}",
        f"  {report.v99_read}",
        f"  signals: {report.triggered_count}/4 triggered",
    ]
    for s in report.signals:
        mark = "+" if s.triggered else "-"
        lines.append(f"    {mark} {s.name}: {s.score:.1f} (w={s.weight})")
    return "\n".join(lines)


def filter_by_phase(reports: list[SkillReport], phase: SkillPhase) -> list[SkillReport]:
    return [r for r in reports if r.phase == phase]


def skilled_tokens(reports: list[SkillReport]) -> list[SkillReport]:
    return [r for r in reports if r.is_skilled]


def sort_by_score(reports: list[SkillReport], descending: bool = True) -> list[SkillReport]:
    return sorted(reports, key=lambda r: r.skill_score, reverse=descending)


def skill_table(reports: list[SkillReport]) -> str:
    header = f"{'SYMBOL':<10} {'PHASE':<10} {'SCORE':>6} {'SIGNALS':>8}"
    sep = "-" * len(header)
    rows = [
        f"{r.symbol:<10} {r.phase:<10} {r.skill_score:>6.1f} {r.triggered_count:>5}/4"
        for r in reports
    ]
    return "\n".join([header, sep] + rows)


def top_elite(reports: list[SkillReport], n: int = 3) -> list[SkillReport]:
    return sort_by_score(skilled_tokens(reports))[:n]
