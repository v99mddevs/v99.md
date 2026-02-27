from .models import SkillPhase, SkillSignal


def compute_skill_score(signals: list[SkillSignal]) -> float:
    return round(sum(s.score * s.weight for s in signals), 1)


def classify_phase(score: float) -> SkillPhase:
    if score >= 76:
        return SkillPhase.ELITE
    if score >= 51:
        return SkillPhase.SKILLED
    if score >= 26:
        return SkillPhase.BASIC
    return SkillPhase.RAW


def get_v99_read(phase: SkillPhase) -> str:
    return {
        SkillPhase.RAW: "v99.md: no skill signature detected. first-timer or exit setup. avoid.",
        SkillPhase.BASIC: "v99.md: basic operator pattern. limited history. proceed with caution.",
        SkillPhase.SKILLED: "v99.md: skilled operator detected. consistent signals across vectors.",
        SkillPhase.ELITE: "v99.md: elite. AI confirms high-skill operator. clean execution fingerprint.",
    }[phase]


def triggered_count(signals: list[SkillSignal]) -> int:
    return sum(1 for s in signals if s.triggered)
