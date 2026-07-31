# 08, Executive Summary for Leadership

**To:** Head of Lending / Chief Risk Officer
**From:** AI Governance / Privacy Operations
**Re:** Deploying the credit-approval model responsibly, risks, controls, and decision
**Length:** ~2 pages

---

## The situation in one paragraph

We want to use a machine-learning model to support loan-approval decisions. This is attractive, faster, more consistent decisions, but under the EU AI Act, automated credit scoring is a **high-risk** use, and under the GDPR it makes a significant automated decision about people. That means we cannot simply switch it on. Deployed carelessly, it exposes us to regulatory penalties, discrimination claims, and reputational damage. Deployed well, it's a genuine asset. This summary sets out the risks and what we've put in place.

## Key risks (plain language)

1. **Discrimination.** The model learns from past lending decisions and can reproduce historical bias against certain groups, then make it look objective. This is the biggest risk, legally and reputationally.
2. **Unlawful automated decisions.** If the model alone declines someone, GDPR requires human review and a right to contest, or we're in breach.
3. **Opacity.** If we can't explain *why* someone was declined, we fail both the AI Act and customer trust.
4. **Silent decay.** A model that's fair today can drift into unfairness unnoticed.

## What we've put in place

| Risk | Control |
|------|---------|
| Discrimination | Bias assessment across subgroups before launch; ongoing fairness monitoring |
| Unlawful automation | Human loan officer makes the final decision; customers can request human review and appeal |
| Opacity | Interpretable model + plain-language explanations of the main decision factors |
| Silent decay | Post-deployment monitoring of performance *and* subgroup fairness, with defined triggers |

## The one decision we need from leadership

**How much accuracy are we willing to trade for fairness?** Fairness definitions conflict mathematically, we cannot maximise everything at once. This is a business and ethical call, not a technical one, and it should be made and documented at leadership level, not left to the model. We recommend prioritising **equal opportunity** (genuinely creditworthy applicants approved at equal rates across groups) and documenting that choice.

## Roadmap

- **Before launch:** finalise bias assessment; confirm human-in-the-loop process; set monitoring thresholds.
- **At launch:** instructions-for-use and training for loan officers; customer transparency notice live.
- **Ongoing:** quarterly fairness and override-rate review; re-assess on significant change.

## The bottom line

Good AI governance here is not a brake on the model, it is what lets us deploy it **confidently and defensibly.** It catches bias before it becomes a headline, keeps us on the right side of the AI Act and GDPR, and gives customers a fair, explainable, contestable decision. That turns a legal risk into a well-run competitive advantage.
