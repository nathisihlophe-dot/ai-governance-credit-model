# 06, Monitoring Plan

**Framework:** AI Act post-market monitoring & record-keeping for high-risk systems; GDPR accountability. *Alignment analysis.*

Governance doesn't stop at deployment. A model that was fair and accurate on day one can degrade, the world changes, the data shifts, and harms can emerge that weren't visible in testing. Monitoring is the ongoing control that catches this.

## What is monitored

| What | Why | Trigger / threshold |
|------|-----|---------------------|
| **Overall performance** (accuracy, error rates) | Model decay over time | Alert if accuracy drops below a set floor |
| **Data drift** | Input population changes from training data | Statistical drift check on key features |
| **Subgroup approval rates** | Fairness can degrade even if overall metrics look fine | Alert if gap between groups widens beyond threshold |
| **Subgroup error rates** | Catch emerging discrimination | Per-group false-negative tracking |
| **Override rate** (human oversight) | Detect rubber-stamping | Alert if overrides approach zero |
| **Appeal / contest outcomes** | Are decisions being successfully challenged? | Review pattern of overturned decisions |

## Why subgroup monitoring is the important one

Overall accuracy can stay healthy while the model quietly gets *worse for one group*. So the monitoring deliberately tracks fairness metrics **per subgroup**, not just aggregate performance, this is the ongoing version of the bias assessment (03), and it's the part that catches discrimination that only shows up in production.

## Logging & record-keeping

The AI Act requires high-risk systems to keep logs enabling traceability. So: decisions, the model version used, the human decision (follow/override + reason), and appeals are all logged. This log **is** the evidence a regulator would ask for, and it feeds the governance register (07).

## Review cadence

- **Continuous:** automated drift and performance alerts.
- **Quarterly:** human review of subgroup fairness metrics and override rates.
- **On trigger:** any breached threshold prompts investigation and possible retraining or rollback.
- **On significant change:** re-run the bias assessment and DPIA.

## Outcome

The model is watched in production for decay, drift, and, most importantly, emerging unfairness, with logged evidence and defined triggers for action. This aligns with the AI Act's post-market monitoring and record-keeping duties and closes the loop: **Risk → Assessment → Controls → Evidence**, continuously.
