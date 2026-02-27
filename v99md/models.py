from dataclasses import dataclass, field
from enum import Enum


class SkillPhase(str, Enum):
    RAW = "RAW"
    BASIC = "BASIC"
    SKILLED = "SKILLED"
    ELITE = "ELITE"


@dataclass
class SkillToken:
    token_mint: str
    symbol: str
    wallet_age_days: float
    prior_success_count: int
    contract_complexity_score: float
    deploy_timing_score: float
    lp_strategy_score: float
    community_build_rate: float
    response_time_hours: float
    cross_chain_presence: int


@dataclass
class SkillSignal:
    name: str
    weight: float
    triggered: bool
    score: float
    raw: dict = field(default_factory=dict)


@dataclass
class SkillReport:
    token_mint: str
    symbol: str
    phase: SkillPhase
    skill_score: float
    signals: list[SkillSignal]
    v99_read: str

    @property
    def is_skilled(self) -> bool:
        return self.phase in (SkillPhase.SKILLED, SkillPhase.ELITE)

    @property
    def triggered_count(self) -> int:
        return sum(1 for s in self.signals if s.triggered)
