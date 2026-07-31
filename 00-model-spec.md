# 00, Model Spec & Build Notes

**This is the part I build myself.** The governance is the deliverable; the model is the thing being governed, and I need to be able to explain how it works, so I write this code, not an AI.

---

## Goal

A simple, honest binary classifier: **given an applicant's features, predict approve / decline for a loan.** It does not need to be accurate or clever. It needs to (a) work, (b) be something I fully understand, and (c) produce outputs I can then assess for bias, transparency, and oversight.

## Dataset (pick one, all public, no real personal data)

- **UCI "Statlog (German Credit)" dataset**, the classic. ~1,000 rows, each a credit applicant labelled good/bad risk, with features like credit history, employment, age, housing, purpose. Small, well-documented, *made for this*.
- Alternative: UCI "Default of Credit Card Clients" (larger), or a Kaggle "loan approval" synthetic set.

German Credit is the recommended pick, it's the standard teaching dataset for exactly this fairness question, and it contains attributes (age, and a foreign-worker flag) that let you do a real bias analysis.

## Build steps (do these yourself)

1. **Load & explore** the data. Understand every column. Know what you're predicting and what each feature means.
2. **Preprocess**, encode categoricals, handle any missing values, split into train/test.
3. **Train a simple model**, start with **logistic regression** (interpretable, and interpretability *matters* for the transparency and oversight sections later). A decision tree or random forest is fine as a second model, but keep at least one interpretable model because your governance analysis will lean on being able to explain decisions.
4. **Evaluate**, accuracy, precision, recall, confusion matrix. Nothing fancy.
5. **Record which features drive decisions**, for logistic regression, the coefficients. This feeds transparency and bias directly.

## The build choices you must be able to defend (your honesty test)

Be ready to answer, without notes:

- **Why logistic regression?** (interpretability, coefficients map to feature influence, suits a high-stakes explainable decision)
- **What does the model actually output?** (a probability, thresholded to approve/decline, and *who sets that threshold* is a governance question)
- **Where could bias enter?** (the training data reflects historical lending decisions, which may embed past discrimination; proxy features like postcode or age)
- **What's the difference between the model being *accurate* and being *fair*?** (a model can be accurate overall and still discriminate against a subgroup)
- **What would you monitor after deployment?** (drift, subgroup approval rates, performance decay)

If you can answer those five cold, the technical half is genuinely yours.

## Suggested stack

Python, `pandas`, `scikit-learn` (`LogisticRegression`, `train_test_split`, `classification_report`), `matplotlib` for one or two plots. Put the notebook/script in `/model` in the repo.

## What to save for the governance artifacts

- The **feature list** and what each represents → feeds GDPR (what personal data) and transparency.
- The **coefficients / feature importance** → feeds transparency and bias.
- **Approval rates broken down by a protected-ish attribute** (age band, foreign-worker flag) → this is the raw material for the bias assessment (03).
- The **confusion matrix and error rates *per subgroup*** → the core of the fairness analysis.

> Once the model runs and you've saved those outputs, the governance artifacts (01–08) wrap around them. Build the model first; the governance describes and controls what you built.
