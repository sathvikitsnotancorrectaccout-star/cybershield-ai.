import re
from urllib.parse import urlparse
import streamlit as st

st.set_page_config(
    page_title="CyberShield AI | Digital Safety Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --------------------------- Premium Black UI ---------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --bg:#080a0f; --panel:#10141d; --line:rgba(255,255,255,.09);
        --muted:#8993a5; --white:#f4f7fb; --blue:#62a8ff; --cyan:#68e0e8; }
html, body, [class*="css"] { font-family:'Manrope',sans-serif; }
.stApp { background:
  radial-gradient(ellipse at 12% 0%, rgba(40,105,190,.16), transparent 34%),
  radial-gradient(ellipse at 92% 14%, rgba(70,90,160,.12), transparent 28%), var(--bg);
  color:var(--white); }
.block-container { max-width:1240px; padding-top:1.6rem; padding-bottom:3rem; }
[data-testid="stHeader"] { background:rgba(8,10,15,.75); }
[data-testid="stSidebar"] { background:#0d1119; }
.hero { position:relative; overflow:hidden; border:1px solid var(--line); border-radius:25px;
  padding:34px 36px; background:linear-gradient(115deg,rgba(18,28,45,.97),rgba(12,16,25,.91));
  box-shadow:0 20px 70px rgba(0,0,0,.28); }
.hero:after { content:""; position:absolute; width:310px;height:310px;right:-80px;top:-140px;
  border-radius:50%;border:1px solid rgba(98,168,255,.22);
  box-shadow:0 0 0 28px rgba(98,168,255,.025),0 0 0 58px rgba(98,168,255,.02); }
.eyebrow { color:var(--cyan); text-transform:uppercase; letter-spacing:3px; font:500 11px 'DM Mono'; }
.hero h1 { font-size:clamp(34px,5vw,57px); line-height:1.05; margin:13px 0 12px;
  letter-spacing:-2.5px; font-weight:800; }
.gradient { background:linear-gradient(90deg,#f5f8ff,#74b7ff,#72e5e5);
  -webkit-background-clip:text;background-clip:text;color:transparent; }
.sub { color:#aab5c6; max-width:650px; font-size:15px; line-height:1.8; }
.pill { display:inline-flex;align-items:center;gap:8px;padding:7px 12px;border-radius:100px;
  background:rgba(104,224,232,.08);border:1px solid rgba(104,224,232,.2);
  color:#8debf0;font:11px 'DM Mono'; }
.dot { width:7px;height:7px;border-radius:50%;background:#68e0b0;box-shadow:0 0 12px #68e0b0; }
.metric { background:linear-gradient(145deg,rgba(21,27,39,.96),rgba(13,17,26,.96));
  border:1px solid var(--line); border-radius:17px; padding:18px 19px; min-height:112px; }
.metric-label { color:var(--muted);font-size:11px;letter-spacing:1.3px;text-transform:uppercase; }
.metric-value { color:#f6f8fc;font-size:28px;font-weight:800;margin-top:8px;letter-spacing:-1px; }
.metric-note { color:#718097;font-size:11px;margin-top:2px; }
.panel { background:rgba(15,20,30,.88);border:1px solid var(--line);border-radius:19px;padding:22px; }
.panel-title { font-size:18px;font-weight:800;letter-spacing:-.4px;margin-bottom:4px; }
.muted { color:var(--muted);font-size:13px;line-height:1.7; }
.section-kicker { color:var(--blue);font:11px 'DM Mono';letter-spacing:2px;text-transform:uppercase; }
div.stButton > button { border-radius:12px; border:1px solid rgba(98,168,255,.4);
  background:linear-gradient(100deg,#2466b8,#347fca);color:white;font-weight:700;
  padding:.68rem 1.15rem;transition:all .2s ease; }
div.stButton > button:hover { transform:translateY(-2px);box-shadow:0 8px 25px rgba(49,126,210,.25);
  border-color:#8ac2ff;color:white; }
.stTextArea textarea, .stTextInput input { background:#0a0e16!important;color:#edf3fc!important;
  border:1px solid rgba(255,255,255,.13)!important;border-radius:12px!important; }
.stTextArea textarea:focus, .stTextInput input:focus { border-color:#62a8ff!important;
  box-shadow:0 0 0 2px rgba(98,168,255,.12)!important; }
.stTabs [data-baseweb="tab-list"] { gap:8px;background:transparent; }
.stTabs [data-baseweb="tab"] { background:#111722;border:1px solid var(--line);
  border-radius:10px;padding:10px 16px;color:#aeb9ca; }
.stTabs [aria-selected="true"] { background:#1a2a40!important;color:#fff!important;
  border-color:rgba(98,168,255,.45)!important; }
div[data-testid="stProgress"] > div > div { background:linear-gradient(90deg,#367ed1,#68e0e8); }
.verdict { border-radius:15px;padding:17px 19px;margin:12px 0;
  background:rgba(255,255,255,.035);border:1px solid var(--line); }
.verdict-high { border-color:rgba(255,91,110,.45);background:rgba(255,70,90,.07); }
.verdict-mid { border-color:rgba(255,190,80,.4);background:rgba(255,190,80,.06); }
.verdict-low { border-color:rgba(90,220,165,.35);background:rgba(90,220,165,.06); }
.flag { padding:10px 12px;margin:7px 0;border-radius:10px;background:#151d2a;
  border:1px solid rgba(255,255,255,.06);font-size:13px;color:#c8d2e0; }
.footer { color:#667286;font-size:11px;text-align:center;padding:25px 0 5px; }
div[data-testid="stAlert"] { border-radius:12px; }
@keyframes float { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-7px)} }
.shield { display:inline-block;animation:float 4s ease-in-out infinite;filter:drop-shadow(0 0 18px rgba(98,168,255,.35)); }
@media(max-width:700px){.hero{padding:25px 21px}.hero h1{letter-spacing:-1.5px}.panel{padding:17px}}
</style>
""", unsafe_allow_html=True)

# ------------------------------ Analysis --------------------------------
URGENT = [
    (r"\b(urgent|immediately|act now|within 24 hours|last warning|final notice)\b",
     "Creates urgency to pressure you into acting quickly."),
    (r"\b(account (will be|is) (blocked|suspended|closed)|account suspension)\b",
     "Threatens account access to push you into clicking or replying."),
    (r"\b(verify (your )?(account|identity|details)|update (your )?(kyc|account))\b",
     "Requests account or identity verification through an unsolicited message."),
    (r"\b(otp|one.time password|password|pin|cvv)\b",
     "Mentions sensitive credentials. Never share OTPs, passwords, PINs or CVVs."),
    (r"\b(prize|winner|won|lottery|free gift|claim your reward)\b",
     "Unexpected prize or reward language can be used in scams."),
    (r"\b(send money|transfer (money|funds)|pay (now|fee)|processing fee)\b",
     "Requests money or a fee before a promised benefit."),
    (r"\b(guaranteed profit|double your money|risk.free returns)\b",
     "Promises unusually certain or high financial returns."),
    (r"\b(you have been selected|congratulations)\b",
     "Unexpected selection or congratulations may be bait."),
]
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "cutt.ly", "rb.gy", "shorturl.at"}

def scan_message(message):
    found = []
    score = 0
    for pattern, explanation in URGENT:
        if re.search(pattern, message, re.I):
            found.append(explanation)
            score += 17
    urls = re.findall(r"(?:https?://|www\.)[^\s<>()]+", message, re.I)
    if urls:
        found.append("Contains a link. Check the destination carefully before opening it.")
        score += 10
    if re.search(r"\b(otp|password|pin|cvv)\b", message, re.I):
        score += 12
    if re.search(r"\b(whatsapp|telegram)\b", message, re.I) and re.search(r"\b(contact|message|join)\b", message, re.I):
        found.append("Moves the conversation to a messaging platform; verify who is contacting you.")
        score += 8
    score = min(score, 100)
    if score >= 55:
        label, level, cls = "High warning signs", "HIGH", "verdict-high"
    elif score >= 25:
        label, level, cls = "Some warning signs", "MEDIUM", "verdict-mid"
    else:
        label, level, cls = "Few warning signs detected", "LOW", "verdict-low"
    return score, label, level, cls, found, urls

def scan_url(raw):
    value = raw.strip()
    if not value:
        return 0, [], "Enter a website address to check."
    candidate = value if "://" in value else "https://" + value
    try:
        parsed = urlparse(candidate)
        host = (parsed.hostname or "").lower()
    except Exception:
        return 0, ["The address could not be parsed."], "Check the spelling of the address."
    flags, score = [], 0
    if not host or "." not in host:
        flags.append("The address does not look like a normal public domain.")
        score += 35
    if parsed.scheme != "https":
        flags.append("It does not use HTTPS. Avoid entering personal information.")
        score += 20
    if host in SHORTENERS:
        flags.append("This is a shortened link, so its final destination is hidden.")
        score += 25
    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", host):
        flags.append("The address uses a raw IP address instead of a familiar domain.")
        score += 25
    if "xn--" in host:
        flags.append("The domain contains encoded characters that can disguise look-alike names.")
        score += 25
    if len(host) > 45:
        flags.append("The domain name is unusually long. Check it carefully.")
        score += 10
    if host.count("-") >= 3:
        flags.append("The domain contains several hyphens; check for impersonation.")
        score += 10
    if not flags:
        flags.append("No basic URL warning patterns were detected. This does not prove the site is safe.")
    return min(score, 100), flags, host

if "scans" not in st.session_state:
    st.session_state.scans = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_done" not in st.session_state:
    st.session_state.quiz_done = False

# -------------------------------- Header ---------------------------------
st.markdown("""
<div class="hero">
  <div class="eyebrow">DIGITAL DEFENCE • INTELLIGENCE • AWARENESS</div>
  <h1><span class="shield">🛡️</span> CyberShield <span class="gradient">AI</span></h1>
  <div class="sub">Your personal digital safety center. Spot suspicious messages, inspect risky links,
  and build smarter online habits — all in one place.</div>
  <div style="margin-top:22px"><span class="pill"><span class="dot"></span> SECURITY CENTER ONLINE</span></div>
</div>
""", unsafe_allow_html=True)

st.write("")
m1, m2, m3, m4 = st.columns(4)
for col, label, value, note in [
    (m1, "TOOLS", "03", "Message • Link • Learn"),
    (m2, "YOUR CHECKS", str(st.session_state.scans), "Checks this session"),
    (m3, "PRIVACY", "LOCAL", "Text is not uploaded by this demo"),
    (m4, "MODE", "DEMO", "Rule-based risk indicators"),
]:
    with col:
        st.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)

st.write("")
tabs = st.tabs(["⚡ Message Scanner", "🔗 Link Inspector", "🎯 Cyber Quiz", "🧠 Safety Guide"])

# ---------------------------- Message Scanner ---------------------------
with tabs[0]:
    left, right = st.columns([1.15, .85], gap="large")
    with left:
        st.markdown('<div class="section-kicker">01 / MESSAGE INTELLIGENCE</div><div class="panel-title">Check a suspicious message</div><div class="muted">Paste an SMS, email, DM or forwarded message. The scanner looks for common scam warning signs.</div>', unsafe_allow_html=True)
        message = st.text_area("Message to inspect", height=205, placeholder="Paste the message here…\n\nExample: Your account will be blocked today. Verify your details using this link.")
        scan_clicked = st.button("⚡ Analyse message", key="scan_message", use_container_width=True)
        if scan_clicked:
            if not message.strip():
                st.warning("Paste a message first so it can be checked.")
            else:
                st.session_state.scans += 1
                score, label, level, css, flags, urls = scan_message(message)
                st.session_state.message_result = (score, label, level, css, flags, urls)
        if "message_result" in st.session_state:
            score, label, level, css, flags, urls = st.session_state.message_result
            st.markdown(f'<div class="verdict {css}"><div class="section-kicker">SCAN RESULT • {level}</div><div style="font-size:23px;font-weight:800;margin:5px 0">{label}</div><div class="muted">Risk indicator score: {score}/100</div></div>', unsafe_allow_html=True)
            st.progress(score / 100)
            st.markdown("**What the scanner noticed**")
            if flags:
                for item in flags:
                    st.markdown(f'<div class="flag">◈ &nbsp;{item}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="flag">No common warning phrases were detected. Stay alert.</div>', unsafe_allow_html=True)
            if urls:
                st.info("This message contains a link. Use the Link Inspector tab to review its basic characteristics.")
            st.caption("This is an educational, rule-based scan — not a definitive fraud verdict. Scammers can write convincing messages that avoid these patterns.")
    with right:
        st.markdown('<div class="panel"><div class="section-kicker">QUICK SAFETY CHECK</div><div class="panel-title">Before you respond</div><p class="muted">Pause and verify independently. A message can look official and still be fake.</p></div>', unsafe_allow_html=True)
        for n, title, body in [
            ("01", "Check the sender", "Look closely for misspellings and unexpected numbers or email addresses."),
            ("02", "Do not share secrets", "Never send OTPs, passwords, PINs or card security codes."),
            ("03", "Verify separately", "Open the official app or type the known website address yourself."),
            ("04", "Avoid pressure", "Urgency, threats and surprise rewards are common manipulation tactics."),
        ]:
            st.markdown(f'<div class="flag"><span style="color:#68e0e8;font-family:DM Mono">{n}</span> &nbsp; <b>{title}</b><br><span style="color:#8993a5">{body}</span></div>', unsafe_allow_html=True)

# ------------------------------ URL Inspector --------------------------
with tabs[1]:
    st.markdown('<div class="section-kicker">02 / LINK INTELLIGENCE</div><div class="panel-title">Inspect a website address</div><div class="muted">Check for a few common URL warning patterns before deciding whether to visit a site.</div>', unsafe_allow_html=True)
    url = st.text_input("Website address", placeholder="example.com or https://example.com")
    if st.button("🔍 Inspect link", key="scan_url"):
        if not url.strip():
            st.warning("Enter a website address first.")
        else:
            st.session_state.scans += 1
            st.session_state.url_result = scan_url(url)
    if "url_result" in st.session_state:
        score, flags, host = st.session_state.url_result
        css = "verdict-high" if score >= 50 else "verdict-mid" if score >= 25 else "verdict-low"
        label = "Review carefully" if score >= 25 else "No basic warning patterns found"
        st.markdown(f'<div class="verdict {css}"><div class="section-kicker">URL REVIEW</div><div style="font-size:22px;font-weight:800">{label}</div><div class="muted">{host} • Indicator score {score}/100</div></div>', unsafe_allow_html=True)
        st.progress(score / 100)
        for flag in flags:
            st.markdown(f'<div class="flag">◈ &nbsp;{flag}</div>', unsafe_allow_html=True)
        st.warning("Important: this tool does not visit the website, check its reputation databases, or guarantee that a link is safe. HTTPS alone does not mean a site is trustworthy.")

# --------------------------------- Quiz ---------------------------------
with tabs[2]:
    st.markdown('<div class="section-kicker">03 / AWARENESS TRAINING</div><div class="panel-title">Can you spot the scam?</div><div class="muted">Try this quick scenario. Learn the safest response.</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel"><div class="eyebrow">SCENARIO 01</div><h3 style="margin-top:10px">A message says you won a phone, but you must pay a small delivery fee through an unfamiliar link.</h3><p class="muted">What is the safest next step?</p></div>', unsafe_allow_html=True)
    answer = st.radio("Choose your response", [
        "Pay quickly before the offer expires",
        "Share the message with friends to check",
        "Do not pay or open the link; verify the offer through the company's official channel",
        "Reply with your personal details to confirm"
    ], index=None)
    if st.button("Check my answer", key="quiz_answer"):
        st.session_state.quiz_done = True
        st.session_state.quiz_correct = answer == "Do not pay or open the link; verify the offer through the company's official channel"
    if st.session_state.quiz_done:
        if st.session_state.get("quiz_correct"):
            st.success("Correct! Unexpected prizes that require a fee are a common warning sign. Verify independently.")
        else:
            st.error("Not quite. The safest choice is to avoid the link and fee, then verify through the company's official channel.")
        st.caption("Remember: never share passwords, OTPs or payment details to claim an unexpected prize.")

# ------------------------------ Safety Guide ---------------------------
with tabs[3]:
    st.markdown('<div class="section-kicker">04 / DIGITAL SELF-DEFENCE</div><div class="panel-title">Your everyday safety guide</div><div class="muted">Small habits make a big difference to your online safety.</div>', unsafe_allow_html=True)
    guides = [
        ("🔐", "Protect your accounts", "Use a unique password for each important account and turn on multi-factor authentication where available."),
        ("📩", "Treat unexpected messages carefully", "Do not trust a message only because it uses a familiar logo, name or profile photo."),
        ("🌐", "Check links before opening", "Look at the actual domain spelling. Be cautious with shortened links and unexpected attachments."),
        ("💳", "Keep payment details private", "Never share OTPs, PINs, passwords or card security codes, even with someone claiming to be support."),
        ("🧭", "Verify through official channels", "Use the official app, a saved bookmark or contact details from a trusted source — not the message itself."),
        ("🆘", "If something feels wrong", "Stop interacting, tell a trusted adult, contact the relevant service through official channels, and report suspected fraud using appropriate local channels."),
    ]
    for icon, title, body in guides:
        st.markdown(f'<div class="flag" style="padding:15px"><span style="font-size:21px">{icon}</span> &nbsp; <b>{title}</b><br><span style="color:#8993a5">{body}</span></div>', unsafe_allow_html=True)

st.markdown("""
<div class="footer">
  CYBERSHIELD AI • PREMIUM BLACK EDITION<br>
  An educational safety tool. Automated checks can make mistakes — always verify independently.
</div>
""", unsafe_allow_html=True)
