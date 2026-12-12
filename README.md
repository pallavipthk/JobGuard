<<<<<<< HEAD
# 🛡️ JobGuard – AI for Fraudulent Job & Internship Detection (AI BuildFest 2026, PS 01)

**Hybrid detector:** a trained TF-IDF (word + char n-gram) Logistic Regression model **+** an India-specific rule engine
(fees, WhatsApp/Telegram-only contact, free-email recruiters, unrealistic pay, Aadhaar/bank requests, task scams, MLM, offer-letter fees).
Output: risk score (0-100), LOW/MEDIUM/HIGH, plain-language reasons with the matched evidence, and highlighted text.

## Run
```bash
pip install -r requirements.txt
python train.py          # trains and saves models/jobguard.joblib
streamlit run app.py     # opens the UI
```

## Use real data (recommended before the demo)
Download Kaggle "Real / Fake Job Posting Prediction" (EMSCAD) → save as `data/fake_job_postings.csv`, re-run `python train.py`.
It is merged automatically with the synthetic India-specific data.

## Files
| File | Purpose |
|---|---|
| `data_gen.py`, `data_gen2.py` | Synthetic Indian-context postings (template + clause-based, with hard negatives) |
| `rules.py` | Explainable red-flag rules (context-aware) |
| `train.py` | Trains + evaluates (also on `eval_set.py`, hand-written postings) |
| `predict.py` | Blends ML probability + rules → risk + explanations |
| `app.py` | Streamlit interface |

## Honest limitations (say this to the judges)
- Synthetic data scores ~99% on its own test split but that is optimistic; on 16 hand-written unseen postings the ML alone got ~81% and the hybrid 100%. Grow `eval_set.py` with real scam messages you collect.
- Advisory tool: can be wrong; no live company/domain verification yet.

## Next steps
Fine-tune MuRIL/DistilBERT on EMSCAD, add domain-age/WHOIS check, Hindi/Marathi UI, browser extension.
=======
# JobGuard
>>>>>>> 9c0bef8b87f1321516162a821ec0a43c2f05cd82
