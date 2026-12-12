"""Clause-based generator: each posting is a random mix of clauses with paraphrases, so the model
learns *cues* (fees, messaging-only, guarantees...) rather than whole templates."""
import random, pandas as pd
import data_gen as g
R = random.Random(11)
pick = R.choice

def money_lo(): return pick(["Rs 300","₹499","Rs. 750","INR 1000","₹1,500","Rs 2500","₹5,000","Rs 12,000","₹25,000"])
def inc_hi(): return pick(["₹3000 daily","Rs 5,000 per day","₹40,000 weekly","Rs 80000 a month","1 lakh per month","₹2000 per hour","Rs 60,000 monthly"])
def sal_ok(): return pick(["₹3.6 LPA","₹6 LPA","₹9 LPA","₹15,000 per month","₹22,000 per month","stipend of ₹8,000 monthly","₹12 LPA","INR 18,000 per month"])
gm = lambda: f"{pick(['hr','jobs','careers','recruiter','hiring'])}{R.randint(1,999)}@{pick(['gmail.com','yahoo.in','outlook.com','rediffmail.com'])}"
ph = lambda: f"+91 {R.randint(7,9)}{R.randint(100000000,999999999)}"

FRAUD = [  # each: list of paraphrases (callable strings)
 lambda: pick([f"A one-time registration fee of {money_lo()} is required.", f"Pay {money_lo()} to confirm your seat.", f"Candidates must deposit {money_lo()} as security, refunded later.",
               f"Send {money_lo()} for your ID card and kit before joining.", f"Training charges {money_lo()} to be paid in advance.", f"Small processing amount of {money_lo()} for verification."]),
 lambda: pick([f"Contact us only on WhatsApp {ph()}.", f"Join our Telegram channel to get the joining link.", f"Message HR on Telegram @{pick(['hrdesk','jobsindia','earnhq'])}{R.randint(1,99)}.",
               f"Interviews are conducted on WhatsApp chat.", f"Drop a hi on WhatsApp {ph()} to apply."]),
 lambda: pick([f"Earn {inc_hi()} from home.", f"Guaranteed income of {inc_hi()}.", f"Make {inc_hi()} working only 2 hours.", f"Salary up to {inc_hi()} for freshers."]),
 lambda: pick(["No interview, direct selection.", "100% job guarantee.", "Instant offer letter on the same day.", "Selection guaranteed for all applicants.", "No test or screening required."]),
 lambda: pick(["Hurry, only 5 seats left!", "Apply now, offer valid for 24 hours.", "Limited vacancies, last date today.", "Urgent hiring, join immediately.", "Seats filling fast, do not miss out."]),
 lambda: pick(["Send your Aadhaar, PAN and bank passbook to proceed.", "Share your bank account details and OTP for salary setup.", "Upload passport and selfie with Aadhaar card.", "Share UPI details to receive joining bonus."]),
 lambda: pick([f"Mail your resume to {gm()}.", f"Contact: {gm()}", f"Send CV to {gm()} with subject APPLY."]),
 lambda: pick(["Dear candidate, you have been selected.", "Congratulations, you are shortlisted for the role.", "Kindly revert back with documents."]),
 lambda: pick(["Complete simple tasks like liking videos and rating products.", "Review hotels on Google Maps and earn commission per task.", "Just copy paste work, typing from mobile.", "Data entry from your smartphone, no target."]),
 lambda: pick(["No experience, no skills, no qualification needed.", "Anyone can apply, even 10th pass.", "Freshers and housewives welcome, any device."]),
 lambda: pick(["Buy the starter package and add members to earn referral income.", "Invest a small amount and earn big returns.", "Grow your network and earn from every joining."]),
 lambda: pick([f"Certificate and offer letter will be issued after payment of {money_lo()}.", f"Pay {money_lo()} for internship certificate."]),
 lambda: pick([f"Overseas jobs in Dubai and Canada, visa guaranteed, processing fee {money_lo()}.", "Direct visa, no IELTS, high salary abroad."]),
]
NEUTRAL_HEAD = lambda: pick([f"{pick(g.cos+['a reputed MNC','a leading company','a top brand','a growing firm'])} is hiring {pick(g.roles)}.",
                             f"Opening for {pick(g.roles)}.", f"Job opportunity: {pick(g.roles)} in {pick(g.cities)}.", f"We need {pick(g.roles)}, work from home."])
LEGIT_CL = [
 lambda: pick([f"Compensation: {sal_ok()}.", f"We offer {sal_ok()} plus standard benefits.", f"CTC {sal_ok()} based on experience."]),
 lambda: pick([f"Requirements: {pick(['B.Tech','BBA','B.Com','any graduate'])} with {', '.join(R.sample(g.skills,2))}.", f"Must know {', '.join(R.sample(g.skills,3))}.", f"Strong grasp of {pick(g.skills)} and teamwork."]),
 lambda: pick(["Selection: aptitude test, technical interview and HR discussion.", "The process has two interview rounds over video call.", "Shortlisted candidates take a case study and a panel interview."]),
 lambda: pick(["Apply on our official careers page.", "Send your CV to hr@company-careers.com.", "Apply via LinkedIn or the company website.", "Apply through the portal; we never charge candidates any fee."]),
 lambda: pick(["You will work with the product team on weekly deliverables.", "Responsibilities include reporting, documentation and stakeholder coordination.", "Mentorship from a senior engineer, 6 month duration."]),
 lambda: pick(["We are an equal opportunity employer.", "Hybrid mode, 3 days in office.", "Location: " + pick(g.cities) + "."]),
 # hard negatives
 lambda: pick(["Recruiters may contact shortlisted candidates on WhatsApp to schedule interviews.", "Aadhaar and PAN are collected only after you accept the offer, for verification.",
               "Apply now, applications close on 30th.", "Immediate joiners preferred.", "Work from home 2 days a week.", f"Earn performance incentives of up to {pick(['10%','20%'])} of base pay.",
               f"Reach us at {pick(['talent','jobs'])}@{pick(['startupco','brightlabs','finedge'])}.in", "Pay is credited by bank transfer on the last working day."]),
]

def fraud_post():
    k = R.randint(2, 5)
    cl = [f() for f in R.sample(FRAUD, k)]
    if R.random() < .35: cl += [R.choice(LEGIT_CL)() for _ in range(R.randint(1, 3))]  # fraud camouflaged with normal text
    R.shuffle(cl)
    return " ".join([NEUTRAL_HEAD()] + cl)

def legit_post():
    cl = [f() for f in R.sample(LEGIT_CL, R.randint(3, 6))]
    if R.random() < .12: cl.append(R.choice(FRAUD)())   # rare lone suspicious-sounding clause in legit text (hard negative)
    R.shuffle(cl)
    return " ".join([NEUTRAL_HEAD()] + cl)

def build(n=5000, fraud_ratio=0.35):
    rows = [(fraud_post(), 1) if R.random() < fraud_ratio else (legit_post(), 0) for _ in range(n)]
    return pd.DataFrame(rows, columns=["text", "label"])
