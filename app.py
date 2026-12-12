import re, streamlit as st
from predict import assess

st.set_page_config(page_title="JobGuard – Fake Job & Internship Detector", page_icon="🛡️", layout="centered")
st.title("🛡️ JobGuard")
st.caption("Paste a job / internship posting (or recruiter message) and check it **before** you apply.")

SAMPLES = {
 "— choose a sample —": "",
 "Suspicious: fee + WhatsApp": "URGENT HIRING! Work from home, earn ₹5,000 daily, no experience needed. Pay a refundable security deposit of Rs 1500 for ID card and kit. Only 5 seats left. Contact on WhatsApp +91 9876543210 or hr.jobs77@gmail.com. No interview, direct selection.",
 "Suspicious: task scam": "Part time job! Complete simple tasks like liking YouTube videos and rating products. Earn ₹3000 daily with only a smartphone. Join our Telegram group t.me/earnnow21 and start today.",
 "Legit: Zoho": "Zoho is hiring Associate Software Developers in Chennai. Fresh graduates may apply. Written test followed by two technical interviews. Apply at careers.zohocorp.com. We never charge candidates any fee.",
}
choice = st.selectbox("Try an example", list(SAMPLES))
text = st.text_area("Job / internship posting", value=SAMPLES[choice], height=220,
                    placeholder="Paste the full description, recruiter email/WhatsApp message, salary and requirements...")

if st.button("Analyse posting", type="primary", disabled=not text.strip()):
    r = assess(text)
    color = {"HIGH": "red", "MEDIUM": "orange", "LOW": "green"}[r["level"]]
    st.markdown(f"### Risk level: :{color}[{r['level']}]  ·  score {r['risk']*100:.0f}/100")
    st.progress(r["risk"])
    c1, c2 = st.columns(2)
    c1.metric("AI model suspicion", f"{r['ml_prob']*100:.0f}%")
    c2.metric("Red-flag rule score", f"{r['rule_score']*100:.0f}%")

    st.subheader("Why this posting may be suspicious" if r["flags"] else "Findings")
    if r["flags"]:
        icon = {3: "🔴", 2: "🟠", 1: "🟡"}
        for f in r["flags"]:
            st.markdown(f"{icon[f['severity']]} **{f['explanation']}**  \n&nbsp;&nbsp;&nbsp;&nbsp;Found: _“{f['evidence']}”_")
    else:
        st.success("No known scam patterns found.")
    if r["ml_terms"]:
        st.caption("Words that pushed the AI model towards 'fraud': " + ", ".join(f"`{t}`" for t in r["ml_terms"]))

    # highlighted text
    hl = text
    for f in r["flags"]:
        hl = re.sub(re.escape(f["evidence"]), lambda m: f"**:red[{m.group(0)}]**", hl, count=1, flags=re.I)
    with st.expander("Posting with red flags highlighted"):
        st.markdown(hl)

    st.subheader("What to do")
    if r["level"] == "LOW":
        st.info("Looks normal, but still verify: check the company's official website/LinkedIn and never pay to get a job.")
    else:
        st.warning("Don't pay money or share Aadhaar/PAN/bank details. Verify the company on its official site, "
                   "and report scams at **cybercrime.gov.in** or helpline **1930**.")
st.divider()
st.caption("Advisory tool only: it estimates risk and can be wrong. Always verify employers independently.")
