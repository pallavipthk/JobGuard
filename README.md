# 🛡️ JobGuard
### AI-Powered Fraudulent Job & Internship Detection

**JobGuard** is an AI-powered job fraud detection system designed to identify suspicious job postings and internship opportunities, with a focus on recruitment scams targeting Indian students and job seekers.

It combines Machine Learning with an India-specific rule engine to detect fraudulent patterns, explain potential risks, and help users make safer career decisions.

---

## 🚀 Key Features

- **Hybrid AI Detection:** Combines TF-IDF (word and character n-grams) with Logistic Regression and a custom rule engine.
- **Risk Scoring:** Generates a fraud risk score between 0 and 100.
- **Risk Classification:** Categorizes opportunities as LOW, MEDIUM, or HIGH risk.
- **Explainable Results:** Provides understandable reasons behind every detected warning.
- **Evidence Highlighting:** Highlights suspicious words and phrases in job descriptions.
- **India-Specific Scam Detection:** Identifies common recruitment fraud patterns relevant to Indian job seekers.

## 🔍 Fraud Patterns Detected

JobGuard checks for suspicious indicators such as:

- Registration, application, and training fees.
- WhatsApp or Telegram-only recruitment communication.
- Recruiters using free email providers.
- Unrealistic salary and payment promises.
- Aadhaar, banking, and sensitive personal information requests.
- Task-based and prepaid assignment scams.
- Multi-Level Marketing (MLM) recruitment patterns.
- Fees demanded for offer letters or job confirmation.

## 🧠 How It Works

JobGuard uses a hybrid detection pipeline:

1. **Input Processing:** Accepts job descriptions and recruitment messages.
2. **ML Prediction:** TF-IDF extracts textual features, and Logistic Regression estimates fraud probability.
3. **Rule Engine:** Evaluates India-specific recruitment fraud indicators.
4. **Risk Blending:** Combines ML predictions and rule-based findings.
5. **Explainability:** Generates risk scores, matched evidence, and highlighted suspicious text.
6. **Final Output:** Displays a LOW, MEDIUM, or HIGH risk assessment.

## 🏗️ Project Structure

| File / Directory | Description |
|---|---|
| `app.py` | Streamlit user interface |
| `server.py` | Application server |
| `index.html` | Frontend interface |
| `train.py` | ML model training and evaluation |
| `predict.py` | Hybrid prediction pipeline |
| `rules.py` | Explainable fraud detection rules |
| `data_gen.py` | Synthetic job posting generation |
| `data_gen2.py` | Clause-based synthetic data generation |
| `eval_set.py` | Hand-written evaluation examples |
| `data/` | Training datasets |
| `models/` | Trained model and metadata |
| `requirements.txt` | Python dependencies |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/pallavipthk/JobGuard.git
cd JobGuard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```powershell
.venv\Scripts\activate
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the model

```bash
python train.py
```

This trains the machine learning model and saves the artifacts in `models/`.

### 5. Launch the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 📊 Dataset & Evaluation

JobGuard supports synthetic Indian-context recruitment data and can incorporate the Kaggle **Real / Fake Job Posting Prediction (EMSCAD)** dataset.

To use EMSCAD:

1. Download the dataset from Kaggle.
2. Save it as `data/fake_job_postings.csv`.
3. Run `python train.py` again.

The training pipeline automatically merges the available real-world dataset with the synthetic Indian-context data.

### Reported Evaluation

| Evaluation | Reported Result |
|---|---|
| Synthetic test split | Approximately 99% |
| 16 hand-written unseen postings – ML alone | Approximately 81% |
| 16 hand-written unseen postings – Hybrid detector | 100% |

**Note:** These are project-reported results, not independently verified benchmarks. The synthetic-data score may be optimistic, and the hand-written evaluation set is small.

## ⚠️ Limitations

- Synthetic training data may not represent all real-world recruitment scams.
- The evaluation dataset needs expansion using real scam and legitimate job postings.
- No live company or recruiter verification is currently implemented.
- No domain-age or WHOIS verification is currently implemented.
- The detector is advisory and may produce false positives or false negatives.

Users should independently verify recruiters and organizations before sharing personal information or making payments.

## 🔮 Future Enhancements

- Fine-tuning MuRIL or DistilBERT for improved contextual detection.
- Hindi and Marathi language support.
- Domain-age and WHOIS-based verification.
- Live company and recruiter verification.
- Browser extension for detecting suspicious job listings.
- Expanded real-world Indian recruitment scam datasets.

## 🛠️ Tech Stack

- **Language:** Python
- **Machine Learning:** Scikit-learn
- **Feature Extraction:** TF-IDF (Word & Character N-grams)
- **Classification:** Logistic Regression
- **Application:** Streamlit
- **Data Processing:** Pandas, NumPy

## 🎯 Project Objective

To make job and internship searching safer by using explainable AI to identify suspicious recruitment practices and empower students and job seekers to recognize potential employment fraud.

---

## 👩‍💻 Author

**Pallavi Pathak**

GitHub: [@pallavipthk](https://github.com/pallavipthk)

**Project:** JobGuard – AI for Fraudulent Job & Internship Detection

---

*Built with Python, Machine Learning, and a focus on safer opportunities.*
