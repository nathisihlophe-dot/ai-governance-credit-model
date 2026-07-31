# 01, EU AI Act Risk Classification

**Framework:** EU AI Act (Regulation (EU) 2024/1689). *This is an alignment analysis, not a formal conformity determination.*

## The AI Act's risk tiers

The Act scales obligations by risk:

| Tier | Meaning | Example |
|------|---------|---------|
| **Unacceptable** | Prohibited outright | Social scoring by public authorities |
| **High-risk** | Heavy obligations before and after deployment | **Creditworthiness / credit scoring** |
| **Limited** | Transparency obligations | Chatbots (must disclose they're AI) |
| **Minimal** | Largely unrestricted | Spam filters |

## Classification of this system

**This credit-approval model is HIGH-RISK.**

Annex III of the AI Act lists as high-risk the use of AI systems intended to **evaluate the creditworthiness of natural persons or establish their credit score** (with a narrow carve-out for detecting financial fraud). A model that decides loan approval falls squarely inside this. So the full high-risk regime applies.

**The bridge from my privacy background:** a high-risk AI system is to the AI Act what high-risk processing is to GDPR Article 35, the risk tier drives the obligations, exactly as processing risk drives the DPIA. Same mental model: **Risk → Assessment → Controls → Evidence.**

## High-risk obligations this triggers

| Obligation (AI Act) | What it means here | Covered in |
|---------------------|--------------------|-----------|
| **Risk management system** | Identify and mitigate risks across the lifecycle | This pack + monitoring (06) |
| **Data governance** | Training data relevant, representative, examined for bias | Bias assessment (03) |
| **Technical documentation** | Records of how the system was built and works | Model spec (00) + this pack |
| **Record-keeping / logging** | Traceability of the system's functioning | Governance register (07), monitoring (06) |
| **Transparency & information to users** | Deployers understand and can use it correctly | Transparency (04) |
| **Human oversight** | Humans can understand, override, and intervene | Human oversight (05) |
| **Accuracy, robustness, security** | Perform consistently; resist error/manipulation | Model spec (00) + monitoring (06) |

## Outcome

The system is high-risk; deployment requires the obligations above to be met and evidenced. This pack is designed to align with them. Where the model is used to make a **fully automated** decision about a person, the GDPR Article 22 safeguards also apply, see the GDPR analysis (02).
