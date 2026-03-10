<div align="center">

![v99.md](https://capsule-render.vercel.app/api?type=waving&color=0,0d0520,a78bfa&height=200&section=header&text=v99.md&fontSize=60&fontColor=a78bfa&fontAlignY=38&desc=AI%20Operator%20Skill%20Classifier%20for%20Solana%20Memecoins&descAlignY=58&descColor=94a3b8)

</div>

Most tokens fail not because of bad luck.

They fail because of bad operators.

People who don't understand LP management. Who can't time a launch. Who write sloppy contracts, build no community, and disappear when things break. The chart eventually reflects the operator — it just takes a few days.

v99.md was built to read the operator before the chart tells you. Every wallet that deploys a memecoin leaves a fingerprint — wallet age, prior launch history, contract architecture, deployment timing, community growth velocity, cross-chain presence. These are not opinions. These are on-chain facts.

v99.md reads that fingerprint and classifies the operator: RAW, BASIC, SKILLED, or ELITE.

ELITE means this person has done it before, built a real community, written clean contracts, and timed the market right. That fingerprint doesn't lie.

RAW means someone opened a wallet last week and launched a token today. v99.md catches it before you do.

The `.md` is the metadata layer — the readable signal extracted from on-chain operator behavior and formatted into a structured skill assessment.

`CA: coming soon`

---

## Skill Classification

| Level | Score | v99 Read |
|-------|-------|----------|
| RAW | 0–25 | *"v99.md: no skill signature detected. first-timer or exit setup. avoid."* |
| BASIC | 26–50 | *"v99.md: basic operator pattern. limited history. proceed with caution."* |
| SKILLED | 51–75 | *"v99.md: skilled operator detected. consistent signals across vectors."* |
| ELITE | 76–100 | *"v99.md: elite. AI confirms high-skill operator. clean execution fingerprint."* |

---

## Install

```bash
pip install v99md
```

## Usage

```python
from v99md import assess, assess_batch, top_skill, SkillToken

token = SkillToken(
    token_mint="V99mdXyz...pump",
    symbol="V99",
    wallet_age_days=540.0,
    prior_success_count=3,
    contract_complexity_score=85.0,
    deploy_timing_score=80.0,
    lp_strategy_score=82.0,
    community_build_rate=22.0,
    response_time_hours=2.0,
    cross_chain_presence=3,
)

report = assess(token)
print(report.phase)        # ELITE
print(report.skill_score)  # 88.4
print(report.v99_read)     # v99.md: elite. AI confirms high-skill operator.
print(report.triggered_count)  # 4
```

### Batch

```python
reports = assess_batch([token1, token2, token3])
best = top_skill([token1, token2, token3])
```

---

## Signals

### operator_signal (weight: 0.35)

```
age_score     = min(wallet_age_days / 3.65, 100)
success_score = min(prior_success_count * 20, 100)

score = age_score * 0.55 + success_score * 0.45
triggered = wallet_age >= 180 days AND prior_success >= 1
```

### contract_signal (weight: 0.30)

```
score = contract_complexity_score * 0.5 + lp_strategy_score * 0.5
triggered = contract_complexity >= 65 AND lp_strategy >= 65
```

### growth_signal (weight: 0.20)

```
rate_score   = min(community_build_rate * 5, 100)
timing_score = deploy_timing_score

score = rate_score * 0.55 + timing_score * 0.45
triggered = build_rate >= 10 holders/day AND timing >= 60
```

### presence_signal (weight: 0.15)

```
response_score = max(0, 100 - response_time_hours * 4)
cross_score    = min(cross_chain_presence * 35, 100)

score = response_score * 0.6 + cross_score * 0.4
triggered = response_time <= 6h AND cross_chain >= 2
```

---

## Stack

- **Python** — core skill engine, 184 tests
- **TypeScript** — React dashboard, live skill feed
- **Docker** — containerized deployment
- **GitHub Actions** — CI on Python 3.11 + 3.12

## Tests

```bash
pytest tests/ -v
# 184 passed
```

## License

MIT
