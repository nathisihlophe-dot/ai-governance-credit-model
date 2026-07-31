# 07, AI Governance Register

**Framework:** accountability across the AI Act and GDPR. *This is the control-tracking artifact, it makes the whole pack look like something produced inside an organisation, not an essay.*

The register tracks each governance control: its status and the evidence behind it. It's the single page a manager or auditor looks at to see "is this system under control?"

| Control | Requirement source | Status | Evidence |
|---------|-------------------|--------|----------|
| Risk classification | AI Act (Annex III) | Complete | AI Act classification (01), high-risk |
| Lawful basis established | GDPR Art. 6 | Complete | GDPR analysis (02) |
| Art. 22 automated-decision safeguards | GDPR Art. 22 | Implemented | Human oversight plan (05) |
| DPIA | GDPR Art. 35 | Complete | DPIA (cross-referenced, 02) |
| Data governance / bias tested | AI Act; non-discrimination | Complete | Bias & fairness assessment (03) |
| Fairness definition chosen & justified | Governance decision | Documented | Bias assessment (03) |
| Transparency to applicants | AI Act; GDPR Art. 13–14 | Implemented | Transparency assessment (04) |
| Instructions-for-use for deployers | AI Act | Complete | Transparency assessment (04) |
| Human oversight (meaningful) | AI Act Art. 14; GDPR Art. 22 | Implemented | Human oversight plan (05) |
| Override-rate monitoring | Anti-rubber-stamp control | Planned | Monitoring plan (06) |
| Technical documentation | AI Act | Complete | Model spec (00) + this pack |
| Logging / record-keeping | AI Act | Implemented | Monitoring plan (06) |
| Post-market monitoring | AI Act | Planned | Monitoring plan (06) |
| Accuracy / robustness | AI Act | Complete | Model spec (00), evaluation |

## Status key

- **Complete**, done and evidenced.
- **Implemented**, designed into the process, operating.
- **Planned**, defined, activates at/after deployment.

## How to read it

Every row ties a **legal or governance requirement** to a **status** and a **piece of evidence** in this pack. That traceability, requirement → control → evidence, is the essence of accountability under both the AI Act and GDPR. If a regulator asked "show me you've governed this system," this register is the index to the answer.

> **Owner:** AI governance / privacy operations. **Review:** quarterly and on significant change.
