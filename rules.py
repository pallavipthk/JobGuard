"""Rule engine: India-specific scam indicators with human-readable explanations."""
import re

FREE_EMAIL = r"[\w.+-]+@(gmail|yahoo|outlook|hotmail|rediffmail|protonmail)\.(com|in)"

# (id, severity 1-3, regex, explanation)
RULES = [
    ("upfront_fee", 3,
     r"(registration|security|training|kit|processing|refundable|joining|verification|id card|laptop)\s*(fee|deposit|charges?|amount)|pay\s*(rs\.?|₹|inr)?\s*\d[\d,]*\s*(to|for|as|towards|now|upfront|in advance)\b|send\s*(rs\.?|₹|inr)\s*\d[\d,]*|processing fee|refundable deposit|confirm (your )?(seat|slot|position).{0,30}(pay|fee|₹|rs)",
     "Asks the applicant to PAY money (fee/deposit/kit). Genuine employers never charge candidates."),
    ("messaging_only", 3,
     r"(whatsapp|telegram|signal)\s*(only|us|number|group|at|on|:)|contact.{0,25}(whatsapp|telegram)|join.{0,20}(telegram|whatsapp)",
     "Recruitment happens only via WhatsApp/Telegram, which is typical of scams."),
    ("free_email", 2, FREE_EMAIL,
     "Recruiter uses a free email (Gmail/Yahoo etc.) instead of an official company domain."),
    ("unrealistic_pay", 3,
     r"(earn|income|salary|stipend|make)\D{0,20}(rs\.?|₹|inr)?\s*\d{1,3}[,]?\d{3}\s*(/|per|a)\s*(day|daily|hour|hr)|\b(lakhs?|1 ?lakh).{0,25}(per|a|/)\s*(week|month).{0,30}(home|no experience|part[- ]?time)|earn.{0,15}(₹|rs\.?)\s*\d{2,3},?\d{3}.{0,20}(weekly|week)",
     "Pay claims look unrealistic for the work described (very high daily/weekly income)."),
    ("no_experience_high_pay", 2,
     r"(no experience|freshers? (can|welcome)|any(one)? can).{0,80}(₹|rs\.?|inr)\s*\d{2},?\d{3}|(₹|rs\.?)\s*\d{2},?\d{3}.{0,80}(no experience|no skills)",
     "High pay promised with 'no experience/skills required'."),
    ("urgency", 2,
     r"(limited|only)\s*\d*\s*(seats|slots|vacancies|positions)|apply (now|immediately|today)|hurry|last (few )?(seats|slots)|offer (expires|valid)|within 24 hours|urgent(ly)? (hiring|joining|requirement)",
     "Uses pressure/urgency tactics to rush applicants."),
    ("instant_offer", 2,
     r"(no|without)\s*(interview|screening|test)|instant (joining|offer|selection)|direct (joining|selection|offer)|100%\s*(selection|placement|guarantee|job guarantee)|guaranteed (job|selection|placement)",
     "Promises a job without interview or with guaranteed selection."),
    ("sensitive_docs", 3,
     r"(aadhaar|aadhar|pan card|bank (account|details|passbook)|passport|otp|cvv|debit card|upi pin|selfie with)",
     "Requests sensitive documents/financial details upfront (identity-theft risk)."),
    ("task_scam", 3,
     r"(lik(?:e|ing)|subscrib(?:e|ing)|rat(?:e|ing)|review(?:ing)?)\s*(youtube|videos?|products?|hotels?|google maps|reels)|(complete|finish)\s*(simple\s*)?tasks?.{0,30}(earn|commission|paid)|data entry.{0,40}(earn|₹|rs).{0,20}(per|/)\s*(page|form)|prepaid tasks?|commission.{0,20}(task|order)",
     "Looks like a 'task/like/review' scam where victims are paid small amounts first and then asked to deposit."),
    ("wfh_vague", 1,
     r"(work from home|wfh|home[- ]based).{0,60}(no (target|investment|age limit)|any (device|smartphone|mobile)|only (smartphone|mobile))|mobile.{0,15}only",
     "Vague work-from-home role requiring just a phone, with no defined responsibilities."),
    ("investment", 3,
     r"(investment|invest)\s*(required|needed|of|amount)|deposit\s*(is\s*)?(required|needed)|(buy|purchase)\s*(a\s*)?(starter|product|package|plan|kit)|mlm|network marketing|referral (income|bonus).{0,20}(join|recruit)|add (members|people)",
     "Requires investment, buying a package, or recruiting others (MLM/pyramid pattern)."),
    ("vague_company", 1,
     r"(reputed|leading|well[- ]known|top|renowned)\s*(mnc|company|firm|organi[sz]ation|brand)\b(?!.{0,5}(inc|ltd|limited|pvt))",
     "Employer is described only vaguely (no real company name given)."),
    ("shortener_link", 2,
     r"(bit\.ly|tinyurl|t\.me|wa\.me|cutt\.ly|rb\.gy|forms\.gle)/\S+",
     "Uses shortened/messaging links instead of an official careers page."),
    ("poor_writing", 1,
     r"(dear (candidate|sir|madam|applicant|student))|(kindly\s+revert\s+back)|(congrat(s|ulations)[^.]{0,30}(selected|shortlisted))",
     "Generic mass-message wording ('Dear candidate', unsolicited 'you are selected')."),
    ("offer_letter_fee", 3,
     r"offer letter.{0,40}(fee|pay|charge|₹|rs)|(pay|fee).{0,40}offer letter|certificate.{0,25}(fee|charges?|₹|rs\.?\s*\d)",
     "Charges for offer letter/certificate — a common internship scam."),
]
_COMPILED = [(i, s, re.compile(p, re.I), e) for i, s, p, e in RULES]


_SAFE_CTX = re.compile(r"(after (you )?(receive|receiving|get|getting|accept\w*)?\s*(an |the |your )?(offer|selection|joining)|at onboarding|during onboarding|background verification|post[- ]offer|once (you )?(join|selected))", re.I)

def run_rules(text: str):
    """Return list of dicts: id, severity, explanation, evidence (matched text)."""
    hits = []
    for rid, sev, rx, expl in _COMPILED:
        m = rx.search(text)
        if m and rid == "sensitive_docs":
            a, b = max(0, m.start() - 120), m.end() + 120
            if _SAFE_CTX.search(text[a:b]): continue
        if m:
            hits.append({"id": rid, "severity": sev, "explanation": expl,
                         "evidence": m.group(0).strip()[:120]})
    hits.sort(key=lambda h: -h["severity"])
    return hits


def rule_score(hits):
    """0..1 score from severity-weighted flags (saturating)."""
    w = sum({1: 0.12, 2: 0.25, 3: 0.45}[h["severity"]] for h in hits)
    return min(1.0, w)
