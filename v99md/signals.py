from .models import SkillSignal, SkillToken


def operator_signal(token: SkillToken) -> SkillSignal:
    age = token.wallet_age_days
    success = token.prior_success_count

    age_score = min(age / 3.65, 100)
    success_score = min(success * 20, 100)

    score = round(age_score * 0.55 + success_score * 0.45, 2)
    triggered = age >= 180 and success >= 1

    return SkillSignal(
        name="operator_signal",
        weight=0.35,
        triggered=triggered,
        score=score,
        raw={"wallet_age_days": age, "prior_success": success},
    )


def contract_signal(token: SkillToken) -> SkillSignal:
    complexity = token.contract_complexity_score
    lp = token.lp_strategy_score

    score = round(complexity * 0.5 + lp * 0.5, 2)
    triggered = complexity >= 65 and lp >= 65

    return SkillSignal(
        name="contract_signal",
        weight=0.30,
        triggered=triggered,
        score=score,
        raw={"contract_complexity": complexity, "lp_strategy": lp},
    )


def growth_signal(token: SkillToken) -> SkillSignal:
    rate = token.community_build_rate
    timing = token.deploy_timing_score

    rate_score = min(rate * 5, 100)
    timing_score = timing

    score = round(rate_score * 0.55 + timing_score * 0.45, 2)
    triggered = rate >= 10.0 and timing >= 60

    return SkillSignal(
        name="growth_signal",
        weight=0.20,
        triggered=triggered,
        score=score,
        raw={"community_build_rate": rate, "deploy_timing": timing},
    )


def presence_signal(token: SkillToken) -> SkillSignal:
    response = token.response_time_hours
    cross = token.cross_chain_presence

    response_score = max(0, 100 - response * 4)
    cross_score = min(cross * 35, 100)

    score = round(response_score * 0.6 + cross_score * 0.4, 2)
    triggered = response <= 6.0 and cross >= 2

    return SkillSignal(
        name="presence_signal",
        weight=0.15,
        triggered=triggered,
        score=score,
        raw={"response_time_h": response, "cross_chain": cross},
    )
