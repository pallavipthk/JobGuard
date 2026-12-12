"""Synthetic India-focused job posting generator (legit + fraud) with hard negatives.
Replace/augment with real data: put EMSCAD 'fake_job_postings.csv' in data/ and train.py merges it."""
import random, pandas as pd

R = random.Random(42)
cos = ["Infosys", "TCS", "Wipro", "Zoho", "Freshworks", "Razorpay", "Tech Mahindra", "Capgemini", "Persistent Systems",
       "Mphasis", "Cognizant", "Swiggy", "Paytm", "Nykaa", "Mindtree", "Godrej Properties", "Larsen & Toubro", "Bosch India",
       "Siemens India", "HDFC Bank", "Kotak Mahindra", "Flipkart", "PhonePe", "Delta Analytics Pvt Ltd", "GreenLeaf Agritech Pvt Ltd",
       "BlueOrbit Software LLP", "Kaveri Textiles Ltd", "Sahyadri Logistics Pvt Ltd"]
cities = ["Mumbai", "Pune", "Bengaluru", "Hyderabad", "Chennai", "Delhi NCR", "Noida", "Ahmedabad", "Kolkata", "Nagpur", "Remote (India)"]
roles = ["Software Engineer", "Data Analyst", "Marketing Intern", "HR Executive", "Content Writer", "Graphic Designer", "Backend Developer",
         "Business Development Associate", "Accounts Executive", "Customer Support Associate", "Mechanical Engineer Trainee",
         "UI/UX Design Intern", "Machine Learning Intern", "Digital Marketing Executive", "Operations Analyst", "Sales Executive"]
skills = ["Python", "SQL", "Excel", "React", "Java", "communication skills", "Figma", "Tableau", "Node.js", "SEO", "Tally", "AutoCAD", "statistics"]

# ---------- LEGIT ----------
def legit():
    c, city, role = R.choice(cos), R.choice(cities), R.choice(roles)
    intern = "Intern" in role
    pay = (f"₹{R.choice([8,10,12,15,20,25])},000 per month stipend" if intern
           else f"₹{R.choice([3.5,4.5,6,8,12,18,24,30])} LPA")
    sk = ", ".join(R.sample(skills, 3))
    parts = [
        f"{c} is hiring a {role} in {city}.",
        f"Responsibilities include {R.choice(['building and maintaining internal tools','analysing weekly business reports','collaborating with cross-functional teams','supporting product launches','documenting processes and reporting to the team lead'])}.",
        f"Requirements: {R.choice(['B.E./B.Tech','BBA/MBA','B.Com/M.Com','any graduate','final-year student'])} with working knowledge of {sk}.",
        f"Compensation: {pay}.",
        f"Selection process: online assessment, technical interview and HR round.",
        f"Apply through our official careers page at careers.{c.split()[0].lower()}.com or send your resume to hr@{c.split()[0].lower()}.com.",
    ]
    R.shuffle(parts[1:5])
    if R.random() < .15: parts.append("We are an equal opportunity employer.")
    if R.random() < .12: parts.append("Please do not share any payment details; we never charge candidates.")
    # hard negatives: legit posts that superficially resemble scams
    if R.random() < .10: parts.append("Our recruiter may also reach out to shortlisted candidates on WhatsApp after your application.")
    if R.random() < .08: parts.append("Please keep your Aadhaar and PAN ready for background verification after you receive an offer.")
    if R.random() < .08: parts.append("Work from home available 2 days a week.")
    if R.random() < .06: parts[-1] = "Apply now, applications close on 30th of this month."
    if R.random() < .08: parts.append(f"Contact: {c.split()[0].lower()}.careers@gmail.com") if "Pvt" in c or "LLP" in c else None
    if R.random() < .05: parts.append("Immediate joiners preferred.")
    return " ".join(parts)

# ---------- FRAUD ----------
def fraud():
    style = R.choice(["fee", "task", "wfh", "dataentry", "offerletter", "mlm", "overseas", "subtle", "subtle", "dm"])
    wa = f"+91 9{R.randint(100000000,999999999)}"
    gm = f"{R.choice(['hr','jobs','recruit','career'])}.{R.choice(['global','india','talent','mnc'])}{R.randint(10,99)}@gmail.com"
    comp = R.choice(["a reputed MNC", "a leading company", "Top MNC", "a well known brand", R.choice(cos)])  # sometimes impersonates real co.
    if style == "fee":
        t = (f"URGENT HIRING in {comp}! Freshers can join immediately. Salary ₹{R.choice([25,30,35,45])},000 per month, no experience needed. "
             f"Pay a refundable security deposit of Rs {R.choice([999,1500,2000,2500,4999])} for ID card and training kit. "
             f"Only {R.randint(3,15)} seats left. Contact on WhatsApp {wa} or mail {gm}.")
    elif style == "task":
        t = (f"Part time job! Complete simple tasks like liking YouTube videos and rating products. Earn ₹{R.choice([3000,5000,8000])} daily. "
             f"Work from home with only a smartphone, no interview. Join our Telegram group t.me/{R.choice(['earnnow','jobs247','wfhindia'])}{R.randint(1,99)} and start today.")
    elif style == "wfh":
        t = (f"Work from home opportunity, earn ₹{R.choice([50,75,90])},000 per week working just {R.randint(2,3)} hours a day. Any device, no target, no age limit. "
             f"100% job guarantee. Dear candidate, you are selected. Share Aadhaar card and bank details to receive your joining kit. WhatsApp: {wa}.")
    elif style == "dataentry":
        t = (f"Data entry operator needed. Earn ₹{R.choice([40,60,100])} per page, up to ₹{R.choice([35,50,80])},000 monthly. "
             f"Registration charges Rs {R.choice([500,750,1200])} one time, refundable after first payout. Apply immediately, limited vacancies. Mail {gm}.")
    elif style == "offerletter":
        t = (f"Internship at {comp} for {R.choice(['B.Tech','BBA','any'])} students. Certificate and stipend ₹{R.choice([10,15,20])},000. "
             f"Pay Rs {R.choice([499,799,1499])} processing fee for offer letter and certificate. Direct selection without interview. Contact {gm}.")
    elif style == "mlm":
        t = (f"Be your own boss! Invest Rs {R.choice([5000,10000,15000])} to buy a starter package and earn referral income by adding members. "
             f"Earn lakhs per month, no experience required. Hurry, offer expires within 24 hours. WhatsApp {wa}.")
    elif style == "overseas":
        t = (f"Jobs in Dubai and Canada, salary ₹{R.choice([1,1.5,2])} lakh per month. No experience, direct visa. Pay Rs {R.choice([25000,45000,60000])} processing fee. "
             f"Send passport copy and bank passbook on WhatsApp {wa}. Guaranteed selection.")
    elif style == "dm":
        t = (f"Hiring {R.choice(roles)} - {comp}. Kindly revert back with your Aadhaar, PAN and photo. Interview on Telegram, no in-person rounds. "
             f"Salary ₹{R.choice([30,40,55])},000. Contact recruiter at {gm}.")
    else:  # subtle: few keywords, professional tone — hardest class
        role = R.choice(roles)
        t = (f"{comp} is looking for a {role}. Work from home, flexible hours, {R.choice(['no experience required','freshers welcome'])}. "
             f"Salary ₹{R.choice([35,45,60])},000 per month. No interview, instant joining. Send your resume to {gm}.")
    return t

def build(n=4000, fraud_ratio=0.35):
    rows = []
    for _ in range(n):
        f = R.random() < fraud_ratio
        rows.append({"text": fraud() if f else legit(), "label": int(f)})
    df = pd.DataFrame(rows)
    # label noise (real data is never perfectly clean)
    flip = df.sample(frac=0.02, random_state=1).index
    df.loc[flip, "label"] = 1 - df.loc[flip, "label"]
    return df

if __name__ == "__main__":
    df = build(); df.to_csv("data/synthetic_jobs.csv", index=False)
    print(df.label.value_counts()); print(df.sample(3, random_state=3).to_string())
