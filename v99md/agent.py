from .models import SkillReport, SkillToken
from .scorer import classify_phase, compute_skill_score, get_v99_read
from .signals import contract_signal, growth_signal, operator_signal, presence_signal


def assess(token: SkillToken) -> SkillReport:
    signals = [
        operator_signal(token),
        contract_signal(token),
        growth_signal(token),
        presence_signal(token),
    ]
    score = compute_skill_score(signals)
    phase = classify_phase(score)
    return SkillReport(
        token_mint=token.token_mint,
        symbol=token.symbol,
        phase=phase,
        skill_score=score,
        signals=signals,
        v99_read=get_v99_read(phase),
    )


def assess_batch(tokens: list[SkillToken]) -> list[SkillReport]:
    return [assess(t) for t in tokens]


def top_skill(tokens: list[SkillToken]) -> SkillReport | None:
    if not tokens:
        return None
    reports = assess_batch(tokens)
    return max(reports, key=lambda r: r.skill_score)


class V99Agent:
    def assess(self, token: SkillToken) -> SkillReport:
        return assess(token)

    def assess_batch(self, tokens: list[SkillToken]) -> list[SkillReport]:
        return assess_batch(tokens)

    def top_skill(self, tokens: list[SkillToken]) -> SkillReport | None:
        return top_skill(tokens)
