# 04, Transparency Assessment

**Framework:** AI Act transparency obligations; GDPR Art. 13–14 and the "meaningful information about the logic" requirement. *Alignment analysis.*

## Two audiences for transparency

Transparency in a credit model isn't one thing, it's owed to two different groups, and they need different things:

**1. The applicant (data subject).** They're entitled to know:
- that an automated system is used in the decision,
- **meaningful information about the logic**, in plain language, the main factors that drive an approve/decline,
- the significance and likely consequences,
- their rights (human review, contest, see 05).

*Meaningful ≠ the raw model.* It does **not** mean handing them the coefficients. It means: *"The main factors in this decision were your credit history, current debt level, and employment status."* That's why an interpretable model (logistic regression) matters, you can actually produce that sentence honestly.

**2. The deployer / internal users.** Loan officers and the organisation need to understand what the system does, its limits, and how to use it correctly (AI Act instructions-for-use). They must know it's a *decision-support* tool with known error rates and subgroup limitations, not an oracle.

## What I can disclose (because the model is interpretable)

*(From the model coefficients saved in the build):*
- The top features driving decisions, e.g. *(insert: "credit history and loan duration were the strongest factors")*.
- The direction of influence, which factors push toward approval vs decline.
- Known limitations, subgroup performance gaps from the bias assessment (03).

## The transparency–accuracy note

A more accurate "black box" model (e.g. a large ensemble) would be *harder* to explain. Choosing an interpretable model is itself a **governance trade-off**: I accepted possibly-lower raw accuracy in exchange for explainability, because a high-risk decision about a person needs to be explainable. That trade-off is documented, not accidental.

## Outcome

Applicants receive a plain-language explanation and notice of automated processing; internal users get instructions-for-use and limitations; the interpretable-model choice makes genuine explanation possible. This aligns with the AI Act transparency duties and GDPR's "meaningful information about the logic."
