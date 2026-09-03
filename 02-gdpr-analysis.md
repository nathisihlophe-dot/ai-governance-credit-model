# 02. GDPR Analysis

**Framework:** GDPR. *Alignment analysis, not a compliance determination.*

A credit model processes personal data to make a significant decision about a person, so GDPR applies in full, and one article in particular: **Article 22 (automated individual decision-making).**

## What personal data is processed

Applicant features used by the model, e.g. financial history, employment, age, housing, purpose of loan. Some of these are ordinary personal data; care is needed that none are **special-category** (Art. 9) or act as a **proxy** for special-category traits (e.g. certain features standing in for ethnicity or health). Identifying proxies is both a GDPR and a bias concern (see 03).

## Lawful basis

- Likely **Art. 6(1)(b) contract** (processing necessary to decide whether to enter a loan contract the applicant requested) and/or **6(1)(f) legitimate interests** / **6(1)(c) legal obligation** (responsible-lending / affordability rules).
- **Consent is usually the wrong basis** here, it isn't freely given when it's a precondition of getting the loan.

## Article 22, the key issue

Article 22 gives individuals the right **not to be subject to a decision based solely on automated processing** that produces legal or similarly significant effects. A loan refusal is a textbook "similarly significant effect."

So if this model **alone** decides approve/decline, Art. 22 is engaged, and one of its exceptions must apply (necessary for a contract, authorised by law, or explicit consent) **plus** safeguards:

- **The right to obtain human intervention.**
- **The right to express one's point of view.**
- **The right to contest the decision.**
- **Meaningful information about the logic involved.**

This is why the **human-oversight plan (05)** isn't optional, it's what keeps the system lawful under Art. 22. Designing a human decision-maker into the loop (not a rubber-stamp) is the safeguard.

## DPIA

Because this is large-scale, high-risk, automated decision-making about individuals, a **DPIA is required (Art. 35)**, mirroring the AI Act's risk-management obligation. The two assessments cover overlapping ground and should cross-reference.

## Transparency

Under Art. 13–14, applicants must be told that automated decision-making is used, and given **meaningful information about the logic** and the significance/consequences. Covered in the transparency assessment (04).

## Summary

GDPR and the AI Act point the same way here: this system needs a lawful basis, a DPIA, transparency, and, because it decides something significant about a person, **real human oversight and a route to contest.** The governance pack is built to align with all of these.
