"""Train the fraud-detection model. Usage: python train.py
Auto-merges real data if data/fake_job_postings.csv (Kaggle EMSCAD) exists."""
import os, json, joblib, numpy as np, pandas as pd
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
import data_gen, data_gen2

os.makedirs("models", exist_ok=True)
df = pd.concat([data_gen.build(3000), data_gen2.build(5000)], ignore_index=True)
if os.path.exists("data/fake_job_postings.csv"):
    r = pd.read_csv("data/fake_job_postings.csv").fillna("")
    r["text"] = (r["title"] + ". " + r["company_profile"] + " " + r["description"] + " " +
                 r["requirements"] + " " + r["benefits"]).str.slice(0, 3000)
    r = r.rename(columns={"fraudulent": "label"})[["text", "label"]]
    print(f"Merged {len(r)} real EMSCAD postings")
    df = pd.concat([df, r], ignore_index=True)

X_tr, X_te, y_tr, y_te = train_test_split(df.text, df.label, test_size=0.2, stratify=df.label, random_state=7)
wv = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, lowercase=True)
cv = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3, sublinear_tf=True, max_features=40000)
Xtr = hstack([wv.fit_transform(X_tr), cv.fit_transform(X_tr)]).tocsr()
Xte = hstack([wv.transform(X_te), cv.transform(X_te)]).tocsr()
clf = LogisticRegression(C=4, max_iter=2000, class_weight="balanced").fit(Xtr, y_tr)

p = clf.predict_proba(Xte)[:, 1]
print(classification_report(y_te, p > .5, target_names=["legit", "fraud"], digits=3))
print("ROC-AUC:", round(roc_auc_score(y_te, p), 4)); print(confusion_matrix(y_te, p > .5))

# Honest check: hand-written postings NOT from the generator templates
from eval_set import EVAL
ev = pd.DataFrame(EVAL, columns=["text", "label"])
Xev = hstack([wv.transform(ev.text), cv.transform(ev.text)]).tocsr()
pe = clf.predict_proba(Xev)[:, 1]
print(f"\nHand-written eval set ({len(ev)}): accuracy ML-only =", round(((pe > .5) == ev.label).mean(), 3))

joblib.dump({"word": wv, "char": cv, "clf": clf}, "models/jobguard.joblib")
json.dump({"n_train": len(X_tr), "auc": float(roc_auc_score(y_te, p))}, open("models/meta.json", "w"))
print("Saved models/jobguard.joblib")
