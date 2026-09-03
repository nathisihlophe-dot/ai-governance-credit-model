# 05. Human Oversight Plan

**Framework:** AI Act Article 14 (human oversight for high-risk systems); GDPR Art. 22 (right to human intervention). *Alignment analysis.*

This is the artifact that keeps the system **lawful**, because GDPR Art. 22 says a person generally can't be subject to a *solely* automated significant decision without safeguards, and the AI Act requires high-risk systems to be overseeable by humans. So oversight isn't a nice-to-have, it's load-bearing.

## The core design decision: human-in-the-loop, not rubber-stamp

The model is positioned as **decision-support, not decision-maker.** A human loan officer makes the final call, informed by the model. Critically, this must be **meaningful** oversight, not a person clicking "approve" on whatever the model says, a rubber-stamp doesn't satisfy Art. 22, because the decision is still effectively automated.

## What meaningful oversight requires (AI Act Art. 14)

The human overseer must be able to:

| Requirement | How it's met here |
|-------------|-------------------|
| **Understand the system's capabilities and limits** | Trained on the model's purpose, error rates, and subgroup limitations (from 03) |
| **Stay aware of automation bias** | Explicitly warned not to over-trust the model's output |
| **Correctly interpret the output** | Given the plain-language factor explanation (from 04) |
| **Decide not to use it / to override** | Empowered and expected to override with documented reasons |
| **Intervene or stop the system** | An off-switch / escalation path exists |

## The individual's safeguards (GDPR Art. 22)

Every applicant subject to the model has:
- the right to **obtain human intervention**,
- the right to **express their view**,
- the right to **contest the decision**,
- a clear, resourced **appeal route**, logged and actioned.

## Guarding against the rubber-stamp trap

To keep oversight real, not cosmetic:
- Officers must **record a reason** when they follow *or* override the model, especially on declines.
- **Override rates are monitored**, an override rate near zero is a red flag that oversight has become rubber-stamping.
- Declines get **more scrutiny** than approvals (a wrong decline harms the applicant most).

## Outcome

A human makes the final significant decision, equipped to understand and override the model, with applicants holding a real right to human review and appeal. This is what aligns the system with Art. 22 and AI Act Art. 14, and the override-rate monitoring is what stops the safeguard from decaying into theatre.
