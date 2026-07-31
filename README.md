# AI Governance Case Study, Credit Approval Model

**A worked AI-governance portfolio project.** It takes a real (small) machine-learning model that predicts credit approval, and wraps it in the governance an organisation would need to deploy it responsibly under the **EU AI Act** and **GDPR**: risk classification, bias assessment, transparency, human oversight, monitoring, and an AI governance register.

> **Note.** The model is built on a public, synthetic/anonymised dataset, no real applicants' data. The point of the project is not a state-of-the-art model; it is to demonstrate that I can **build an AI system and then govern it**, the combination most privacy/AI-governance candidates cannot show.

---

## Why credit approval

Automated credit scoring is a **named high-risk use case** under the EU AI Act (Annex III, access to essential private services, including creditworthiness evaluation). It also processes personal data under the GDPR and can produce **automated decisions with legal or similarly significant effects** (GDPR Art. 22). So it sits exactly where AI governance, privacy, and financial regulation meet, the highest-scrutiny corner of the market.

---

## The four questions this project answers

**1. What is the problem?**
An organisation wants to use a machine-learning model to help decide who gets a loan. That creates AI-Act obligations (it's high-risk), GDPR obligations (personal data, automated decisions), and fairness risk (the model can discriminate against protected groups). It cannot simply be switched on.

**2. What did I produce?**
A working credit-approval model **plus** a full governance pack: AI Act risk classification, GDPR analysis, a bias/fairness assessment, a transparency assessment, a human-oversight plan, a monitoring plan, and an AI governance register tracking each control.

**3. How does it align with the rules?**
The governance maps to the AI Act's high-risk obligations (risk management, data governance, technical documentation, transparency, human oversight, record-keeping) and to GDPR (lawful basis, Art. 22 automated-decision safeguards, DPIA). *Nothing here is a compliance determination, the artifacts are designed to align with these frameworks; a formal finding is for a DPO/regulator.*

**4. What business value does it provide?**
It lets the organisation deploy the model **confidently and defensibly**, catching bias before it causes harm or legal exposure, giving customers a right to explanation and human review, and producing the documentation a regulator will ask for. Governance here is what makes the model *usable*, not a blocker.

---

## Contents

| # | Artifact | Anchor |
|---|----------|--------|
| 00 | [Model spec & build notes](00-model-spec.md) | The model itself |
| 01 | [AI Act risk classification](01-ai-act-classification.md) | EU AI Act |
| 02 | [GDPR analysis](02-gdpr-analysis.md) | GDPR, Art. 22 |
| 03 | [Bias & fairness assessment](03-bias-assessment.md) | AI Act data governance / non-discrimination |
| 04 | [Transparency assessment](04-transparency.md) | AI Act transparency |
| 05 | [Human oversight plan](05-human-oversight.md) | AI Act Art. 14 |
| 06 | [Monitoring plan](06-monitoring.md) | AI Act post-market monitoring |
| 07 | [AI governance register](07-governance-register.md) | Accountability |
| 08 | [Executive summary](08-executive-summary.md) | Leadership |

---

*Author: Nathi Sihlophe, AI governance portfolio. The model code lives in `/model` and is my own work.*
