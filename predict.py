"""Inference: blends ML probability with rule-based red flags + gives explanations."""
import re, joblib, numpy as np
from scipy.sparse import hstack
from rules import run_rules, rule_score

_M = None
def _load():
    global _M
    if _M is None: _M = joblib.load("models/jobguard.joblib")
    return _M

def ml_prob_and_terms(text, top=6):
    m = _load()
    xw, xc = m["word"].transform([text]), m["char"].transform([text])
    X = hstack([xw, xc]).tocsr()
    p = float(m["clf"].predict_proba(X)[0, 1])
    nw = xw.shape[1]
    coef = m["clf"].coef_[0][:nw]
    contrib = xw.multiply(coef).tocoo()
    names = m["word"].get_feature_names_out()
    items = sorted(((names[j], v) for j, v in zip(contrib.col, contrib.data) if v > 0), key=lambda t: -t[1])
    return p, [t for t, _ in items[:top]]

def assess(text: str):
    text = (text or "").strip()
    p_ml, terms = ml_prob_and_terms(text)
    hits = run_rules(text)
    rs = rule_score(hits)
    # blend: rules are high-precision, ML covers wording not in rules; severe flag sets a floor
    risk = 0.5 * p_ml + 0.5 * rs
    risk = max(risk, 0.75 * rs, 0.30 * p_ml)
    if any(h["severity"] == 3 for h in hits): risk = max(risk, 0.60)
    if len([h for h in hits if h["severity"] >= 2]) >= 2: risk = max(risk, 0.70)
    risk = float(min(1.0, risk))
    level = "HIGH" if risk >= 0.65 else "MEDIUM" if risk >= 0.35 else "LOW"
    return {"risk": risk, "level": level, "ml_prob": p_ml, "rule_score": rs, "flags": hits, "ml_terms": terms}
