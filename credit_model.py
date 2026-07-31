"""
Credit Approval Model, portfolio project.
A simple, interpretable logistic-regression classifier that predicts loan approval,
built to be governed (see the governance pack in the parent folder).

The dataset is synthetic (no real applicants). It deliberately contains historical
bias against 'foreign_worker' status, so the fairness analysis has something real
to find, mirroring how real credit data embeds past discrimination.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report

# 1. Load data
df = pd.read_csv("credit_data.csv")
X = df.drop(columns=["approved"])
y = df["approved"]                       # 1 = approved (good risk), 0 = declined

# 2. Split into train/test
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# 3. Scale features (logistic regression works better on standardised inputs)
scaler = StandardScaler()
Xtr_s = scaler.fit_transform(Xtr)
Xte_s = scaler.transform(Xte)

# 4. Train an interpretable model.
#    Logistic regression is chosen ON PURPOSE: its coefficients tell us which
#    features drive a decision, which we need for transparency and oversight.
model = LogisticRegression(max_iter=1000)
model.fit(Xtr_s, ytr)

# 5. Evaluate overall performance
pred = model.predict(Xte_s)
print("=== Overall performance ===")
print(classification_report(yte, pred, digits=3))

# 6. Feature influence, the drivers of each decision
coefs = pd.Series(model.coef_[0], index=X.columns).sort_values()
print("=== Feature coefficients (what drives the decision) ===")
print(coefs.round(3))

# 7. Fairness analysis, approval and error rates per subgroup.
#    A model can be accurate overall and still unfair to a subgroup.
te = Xte.copy(); te["actual"] = yte.values; te["pred"] = pred
print("=== Fairness by group (foreign_worker) ===")
for g, name in [(0, "Domestic"), (1, "Foreign worker")]:
    sub = te[te.foreign_worker == g]
    approval = sub.pred.mean()
    worthy = sub[sub.actual == 1]          # people who genuinely merited approval
    fnr = (worthy.pred == 0).mean()        # of those, how many were wrongly declined
    print(f"{name:15s} approval={approval:.1%}  wrongly-declined-if-creditworthy={fnr:.1%}  n={len(sub)}")
