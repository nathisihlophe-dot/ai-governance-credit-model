# 00, Model Spec & Build Notes

The model itself — what's being governed by the rest of this repo.

---

## Goal

A simple binary classifier that predicts loan approve/decline from an applicant's features. Deliberately basic, so the focus stays on governing the model rather than optimising it — the outputs need to be something that can be assessed for bias, transparency, and oversight.

## Dataset

Public data only, no real personal data.

- **UCI "Statlog (German Credit)" dataset** — ~1,000 rows, each a credit applicant labelled good/bad risk, with features like credit history, employment, age, housing, and purpose. Small, well-documented, and the standard teaching dataset for exactly this fairness question. It includes attributes (age, and a foreign-worker flag) that support a genuine bias analysis.
- Alternatives: UCI "Default of Credit Card Clients" (larger), or a Kaggle "loan approval" synthetic set.

## Build steps

1. **Load and explore** the data — every column, what's being predicted, and what each feature represents.
2. **Preprocess** — encode categoricals, handle missing values, split into train/test.
3. **Train** — logistic regression, chosen for interpretability, since the coefficients map directly to feature influence and matter for the transparency and oversight sections later.
4. **Evaluate** — accuracy, precision, recall, confusion matrix.
5. **Record which features drive decisions** — the logistic regression coefficients, which feed directly into transparency and bias analysis.

## Design decisions

- **Model: logistic regression.** Chosen for interpretability — coefficients map directly to feature influence, which suits a high-stakes, explainable decision.
- **Output: a probability**, thresholded to approve/decline. Where that threshold is set is itself a governance decision, not just a technical one.
- **Bias risk:** training data reflects historical lending decisions, which may embed past discrimination. Proxy features like postcode or age can reintroduce bias even without an explicit protected attribute.
- **Accuracy vs fairness:** these are different measures — a model can be accurate overall while still discriminating against a subgroup.
- **Post-deployment monitoring:** drift, subgroup approval rates, and performance decay over time.

## Suggested stack

Python, `pandas`, `scikit-learn` (`LogisticRegression`, `train_test_split`, `classification_report`), `matplotlib` for one or two plots. Notebook/script kept in `/model`.

## What feeds the governance artifacts

- **Feature list** and what each represents → feeds GDPR (what personal data) and transparency.
- **Coefficients / feature importance** → feeds transparency and bias.
- **Approval rates broken down by a protected-ish attribute** (age band, foreign-worker flag) → raw material for the bias assessment (03).
- **Confusion matrix and error rates per subgroup** → the core of the fairness analysis.

> The model was built first; the governance artifacts (01–08) describe and control what was built.
