# 03, Bias & Fairness Assessment

**Framework:** AI Act data-governance & non-discrimination obligations; GDPR fairness principle. *This is where the technical and the governance halves meet, and where most privacy people can't follow. It's the differentiator.*

## Why a credit model can be biased

The model learns from **historical lending decisions.** If past decisions were biased, against certain ages, nationalities, neighbourhoods, the model learns and reproduces that bias, then launders it as "objective." Three specific entry points:

1. **Biased training labels**, the "good/bad risk" labels reflect past human decisions that may have discriminated.
2. **Proxy features**, a feature like postcode, or "foreign worker," can stand in for a protected characteristic (ethnicity, nationality) even if that characteristic is never used directly.
3. **Unrepresentative data**, if a group is underrepresented in the data, the model performs worse for them.

## What I tested (using the model outputs)

*Using the subgroup breakdowns saved from the model build (00):*

- **Approval rate by subgroup**, do different groups (e.g. age bands, foreign-worker status) get approved at materially different rates?
- **Error rates by subgroup**, is the model *wrong* more often for one group? A model can be accurate overall yet fail a subgroup.
- **Which features carry the most weight**, from the model coefficients, are any of them proxies for protected traits?

*(Insert your actual numbers here once the model runs, e.g. "approval rate was X% for group A vs Y% for group B; false-negative rate was higher for group B, meaning creditworthy applicants in that group were wrongly declined more often.")*

## Fairness is not the same as accuracy

The key governance point: **a model can be highly accurate and still unfair.** Overall accuracy hides subgroup harm. So the assessment doesn't just ask "is it accurate?", it asks "is it accurate *and fair across groups*?" These can trade off, and choosing the balance is a **governance decision, not a technical one.**

## Common fairness metrics (and their tension)

| Metric | Question it asks |
|--------|------------------|
| Demographic parity | Do groups get approved at equal rates? |
| Equal opportunity | Among genuinely creditworthy applicants, is the approval rate equal across groups? |
| Equalised odds | Are both error types equal across groups? |

These **cannot all be satisfied at once**, improving one can worsen another. Deciding which fairness definition matters for *this* use is a documented governance/leadership call, not something the data scientist decides silently.

## Mitigations

| Issue | Mitigation |
|-------|-----------|
| Proxy features | Identify and remove/justify features standing in for protected traits |
| Label bias | Acknowledge in documentation; monitor subgroup outcomes post-deployment |
| Subgroup error gaps | Reweight, resample, or adjust thresholds; re-test |
| Ongoing drift | Monitor subgroup approval/error rates over time (see 06) |

## Outcome

Bias is assessed before deployment, subgroup outcomes are documented, the chosen fairness definition is recorded with its justification, and subgroup metrics are monitored on an ongoing basis. This directly satisfies the AI Act's data-governance and the GDPR fairness expectations, and it's the part of the pack that proves I understand the *system*, not just the *law*.
