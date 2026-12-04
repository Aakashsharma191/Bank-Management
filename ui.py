import html
import json
import random
import string
from pathlib import Path

import streamlit as st

# ------------------------------------------------------------------ setup
DB = Path(__file__).parent / "data.json"
MAX_DEPOSIT = 10000

st.set_page_config(page_title="Nova Bank", page_icon="🏦", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
[data-testid="stToolbar"], footer, #MainMenu { display: none !important; }
header[data-testid="stHeader"] { background: transparent; }

.stApp {
  background:
    radial-gradient(1100px 560px at 8% -10%, #1f2d66 0%, transparent 60%),
    radial-gradient(900px 500px at 100% 0%, #3d1c70 0%, transparent 55%),
    #0b1020;
}
.block-container { padding-top: 2.2rem; max-width: 1100px; }

section[data-testid="stSidebar"] {
  background: rgba(255,255,255,.03);
  border-right: 1px solid rgba(255,255,255,.08);
}
.brand { display:flex; align-items:center; gap:12px; margin: 4px 0 18px 0; }
.brand .logo {
  width:44px; height:44px; border-radius:14px; display:flex; align-items:center;
  justify-content:center; font-size:22px;
  background: linear-gradient(135deg,#6a5cff,#b04bff 60%,#ff6ac1);
  box-shadow: 0 8px 24px rgba(106,92,255,.45);
}
.brand .name { font-weight:800; font-size:20px; letter-spacing:.2px; }
.brand .tag { font-size:12px; color:#9aa4c7; margin-top:-2px; }

div[role="radiogroup"] > label {
  background: rgba(255,255,255,.04); border:1px solid rgba(255,255,255,.07);
  border-radius:14px; padding:10px 14px; margin-bottom:8px; transition:.2s;
}
div[role="radiogroup"] > label:hover { background: rgba(139,123,255,.18); transform: translateX(3px); }
div[role="radiogroup"] > label:has(input:checked) {
  background: linear-gradient(135deg, rgba(106,92,255,.55), rgba(176,75,255,.45));
  border-color: rgba(176,75,255,.8);
}
div[role="radiogroup"] > label > div:first-child { display:none; }

.hero {
  border-radius: 26px; padding: 38px 40px; margin-bottom: 26px; position: relative; overflow: hidden;
  background: linear-gradient(135deg, rgba(106,92,255,.35), rgba(255,106,193,.18));
  border: 1px solid rgba(255,255,255,.12);
}
.hero h1 { font-size: 40px; font-weight: 800; margin: 0 0 8px 0; line-height: 1.15; }
.hero p { color:#c4ccea; font-size:16px; margin:0; max-width:560px; }
.hero .glow { position:absolute; right:-60px; top:-60px; width:260px; height:260px; border-radius:50%;
  background: radial-gradient(circle, rgba(255,106,193,.55), transparent 65%); }

.page-title { font-size: 30px; font-weight: 800; margin-bottom: 2px; }
.page-sub { color:#9aa4c7; margin-bottom: 22px; }

.stat {
  background: rgba(255,255,255,.05); border:1px solid rgba(255,255,255,.09);
  border-radius: 20px; padding: 22px 24px; backdrop-filter: blur(8px);
}
.stat .label { color:#9aa4c7; font-size:13px; font-weight:600; text-transform:uppercase; letter-spacing:.8px; }
.stat .value { font-size:32px; font-weight:800; margin-top:6px; }

.feature {
  background: rgba(255,255,255,.04); border:1px solid rgba(255,255,255,.08);
  border-radius: 18px; padding: 18px 20px; height: 100%;
}
.feature .ic { font-size: 24px; }
.feature .t { font-weight:700; margin-top:6px; }
.feature .d { color:#9aa4c7; font-size:13.5px; margin-top:2px; }

[data-testid="stForm"] {
  background: rgba(255,255,255,.04); border:1px solid rgba(255,255,255,.1);
  border-radius: 22px; padding: 26px;
}
.stTextInput input, .stNumberInput input, .stTextArea textarea {
  background: rgba(255,255,255,.06) !important; border-radius: 12px !important;
  border: 1px solid rgba(255,255,255,.12) !important;
}
.stTextInput input:focus, .stNumberInput input:focus { border-color:#8b7bff !important; box-shadow:0 0 0 3px rgba(139,123,255,.25) !important; }

.stFormSubmitButton button, .stButton button {
  width: 100%; border: 0; border-radius: 14px; padding: .7rem 1rem; font-weight: 700; color:#fff;
  background: linear-gradient(135deg,#6a5cff,#b04bff 60%,#ff6ac1);
  box-shadow: 0 10px 26px rgba(106,92,255,.4); transition: .2s;
}
.stFormSubmitButton button:hover, .stButton button:hover { transform: translateY(-2px); filter: brightness(1.08); color:#fff; }
.danger .stFormSubmitButton button { background: linear-gradient(135deg,#ff4d6d,#c9184a); box-shadow: 0 10px 26px rgba(255,77,109,.35); }

.bcard {
  background: linear-gradient(135deg,#6a5cff 0%,#b04bff 55%,#ff6ac1 100%);
  border-radius: 24px; padding: 26px 30px; color:#fff; max-width: 470px;
  box-shadow: 0 24px 60px rgba(106,92,255,.4); position: relative; overflow: hidden; margin-bottom: 18px;
}
.bcard::after { content:""; position:absolute; right:-70px; bottom:-90px; width:240px; height:240px; border-radius:50%; background: rgba(255,255,255,.13); }
.bcard .top { display:flex; justify-content:space-between; align-items:center; font-weight:700; letter-spacing:.5px; }
.bcard .chip { width:48px; height:36px; border-radius:8px; background: linear-gradient(135deg,#ffe9a8,#d9a441); margin: 22px 0 14px; }
.bcard .acc { font-size: 26px; font-weight: 700; letter-spacing: 3px; font-family: 'Courier New', monospace; }
.bcard .row { display:flex; justify-content:space-between; align-items:flex-end; margin-top:18px; position:relative; z-index:1; }
.bcard .small { font-size:11px; opacity:.8; text-transform:uppercase; letter-spacing:1px; }
.bcard .big { font-size:18px; font-weight:700; }

.kv { display:flex; justify-content:space-between; padding:12px 4px; border-bottom:1px solid rgba(255,255,255,.07); }
.kv:last-child { border-bottom: 0; }
.kv .k { color:#9aa4c7; } .kv .v { font-weight:600; }
.panel { background: rgba(255,255,255,.04); border:1px solid rgba(255,255,255,.09); border-radius:20px; padding:12px 22px; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ------------------------------------------------------------------ data layer
def load() -> list:
    if DB.exists() and DB.stat().st_size > 0:
        try:
            return json.loads(DB.read_text())
        except json.JSONDecodeError:
            return []
    return []


def save(data: list) -> None:
    DB.write_text(json.dumps(data, indent=2))


def generate_account(data: list) -> str:
    while True:
        chars = (
            random.choices(string.digits, k=3)
            + random.choices(string.ascii_letters, k=2)
            + random.choices("@#$%^&*!", k=1)
        )
        random.shuffle(chars)
        acc = "".join(chars)
        if not any(u["accountNo."] == acc for u in data):
            return acc


def authenticate(data: list, acc: str, pin_text: str):
    acc = acc.strip().strip("\"'").strip()
    pin_text = pin_text.strip()
    if not acc or not pin_text.isdigit():
        return None
    for u in data:
        if u["accountNo."] == acc and u["pin"] == int(pin_text):
            return u
    return None


def money(x) -> str:
    return f"₹{x:,}"


def valid_pin(p: str) -> bool:
    return p.isdigit() and len(p) == 4 and not p.startswith("0")


def valid_phone(p: str) -> bool:
    return p.isdigit() and len(p) == 10


def valid_email(e: str) -> bool:
    return "@" in e and "." in e.split("@")[-1] and " " not in e


# ------------------------------------------------------------------ UI helpers
def page_header(title: str, sub: str):
    st.markdown(f'<div class="page-title">{title}</div><div class="page-sub">{sub}</div>', unsafe_allow_html=True)


def bank_card(u: dict):
    st.markdown(
        '<div class="bcard">'
        '<div class="top"><span>NOVA BANK</span><span>PLATINUM</span></div>'
        '<div class="chip"></div>'
        f'<div class="acc">{html.escape(str(u["accountNo."]))}</div>'
        '<div class="row">'
        f'<div><div class="small">Account holder</div><div class="big">{html.escape(str(u["name"]))}</div></div>'
        f'<div style="text-align:right"><div class="small">Balance</div><div class="big">{money(u["balance"])}</div></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )


def login_fields():
    c1, c2 = st.columns(2)
    acc = c1.text_input("Account number", placeholder="e.g. 4a7C$2")
    pin = c2.text_input("PIN", type="password", max_chars=4, placeholder="4-digit PIN")
    return acc, pin


BAD_LOGIN = "Account number ya PIN galat hai. Dobara check karo."


# ------------------------------------------------------------------ pages
def page_dashboard(data):
    total = sum(u["balance"] for u in data)
    avg = total // len(data) if data else 0
    st.markdown(
        '<div class="hero"><div class="glow"></div>'
        "<h1>Banking, made<br>effortlessly simple.</h1>"
        "<p>Open accounts, move money and manage your details — secure, fast and beautifully clear.</p></div>",
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3)
    for col, label, value in [
        (c1, "Total accounts", f"{len(data)}"),
        (c2, "Total deposits", money(total)),
        (c3, "Average balance", money(avg)),
    ]:
        col.markdown(f'<div class="stat"><div class="label">{label}</div><div class="value">{value}</div></div>', unsafe_allow_html=True)

    st.write("")
    feats = [
        ("➕", "Open Account", "Get a unique account number instantly."),
        ("💰", "Deposit", f"Add funds, up to {money(MAX_DEPOSIT)} per transaction."),
        ("💸", "Withdraw", "Instant withdrawal with balance protection."),
        ("🪪", "Account Details", "View your card and profile in one place."),
    ]
    cols = st.columns(4)
    for col, (ic, t, d) in zip(cols, feats):
        col.markdown(f'<div class="feature"><div class="ic">{ic}</div><div class="t">{t}</div><div class="d">{d}</div></div>', unsafe_allow_html=True)


def page_create(data):
    page_header("Open a new account", "Fill in your details. You must be 18+ with a 4-digit PIN.")
    with st.form("create"):
        c1, c2 = st.columns(2)
        name = c1.text_input("Full name")
        age = c2.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        phone = c1.text_input("Phone number", max_chars=10, placeholder="10 digits")
        email = c2.text_input("Email address")
        pin = c1.text_input("Choose PIN", type="password", max_chars=4, placeholder="4 digits")
        pin2 = c2.text_input("Confirm PIN", type="password", max_chars=4)
        ok = st.form_submit_button("Create account")

    if not ok:
        return
    errors = []
    if not name.strip():
        errors.append("Name khali nahi ho sakta.")
    if age < 18:
        errors.append("Account ke liye age 18 ya usse zyada honi chahiye.")
    if not valid_phone(phone.strip()):
        errors.append("Phone number 10 digits ka hona chahiye.")
    if not valid_email(email.strip()):
        errors.append("Valid email daalo.")
    if not valid_pin(pin.strip()):
        errors.append("PIN 4 digits ka hona chahiye aur 0 se start nahi hona chahiye.")
    elif pin.strip() != pin2.strip():
        errors.append("Dono PIN match nahi kar rahe.")
    if errors:
        for e in errors:
            st.error(e)
        return

    info = {
        "name": name.strip(),
        "age": int(age),
        "Phone": int(phone.strip()),
        "email": email.strip(),
        "pin": int(pin.strip()),
        "accountNo.": generate_account(data),
        "balance": 0,
    }
    data.append(info)
    save(data)
    st.success("Account successfully ban gaya! 🎉")
    st.balloons()
    bank_card(info)
    st.warning(f"Apna account number yaad rakho / save karlo: **{info['accountNo.']}**")


def page_deposit(data):
    page_header("Deposit money", f"Add funds to your account (max {money(MAX_DEPOSIT)} per deposit).")
    with st.form("deposit"):
        acc, pin = login_fields()
        amount = st.number_input("Amount (₹)", min_value=1, max_value=MAX_DEPOSIT, value=500, step=100)
        ok = st.form_submit_button("Deposit now")
    if ok:
        u = authenticate(data, acc, pin)
        if not u:
            st.error(BAD_LOGIN)
            return
        u["balance"] += int(amount)
        save(data)
        st.success(f"{money(int(amount))} deposit ho gaye.")
        bank_card(u)


def page_withdraw(data):
    page_header("Withdraw money", "Take money out of your account securely.")
    with st.form("withdraw"):
        acc, pin = login_fields()
        amount = st.number_input("Amount (₹)", min_value=1, value=500, step=100)
        ok = st.form_submit_button("Withdraw now")
    if ok:
        u = authenticate(data, acc, pin)
        if not u:
            st.error(BAD_LOGIN)
            return
        if u["balance"] < amount:
            st.error(f"Insufficient balance. Aapke account me sirf {money(u['balance'])} hain.")
            return
        u["balance"] -= int(amount)
        save(data)
        st.success(f"{money(int(amount))} withdraw ho gaye.")
        bank_card(u)


def page_details(data):
    page_header("Account details", "Verify yourself to view your card and profile.")
    with st.form("details"):
        acc, pin = login_fields()
        ok = st.form_submit_button("View details")
    if ok:
        u = authenticate(data, acc, pin)
        if not u:
            st.error(BAD_LOGIN)
            return
        left, right = st.columns([1.1, 1])
        with left:
            bank_card(u)
        with right:
            rows = [
                ("Name", u["name"]),
                ("Age", u["age"]),
                ("Phone", u["Phone"]),
                ("Email", u["email"]),
                ("PIN", "••••"),
                ("Balance", money(u["balance"])),
            ]
            body = "".join(
                f'<div class="kv"><span class="k">{k}</span><span class="v">{html.escape(str(v))}</span></div>' for k, v in rows
            )
            st.markdown(f'<div class="panel">{body}</div>', unsafe_allow_html=True)


def page_update(data):
    page_header("Update details", "Leave a field empty if you don't want to change it. Account number and balance can't be changed.")
    with st.form("update"):
        acc, pin = login_fields()
        st.markdown("**New details**")
        c1, c2 = st.columns(2)
        name = c1.text_input("New name")
        age = c2.text_input("New age")
        email = c1.text_input("New email")
        phone = c2.text_input("New phone", max_chars=10)
        new_pin = c1.text_input("New PIN", type="password", max_chars=4)
        ok = st.form_submit_button("Save changes")
    if not ok:
        return
    u = authenticate(data, acc, pin)
    if not u:
        st.error(BAD_LOGIN)
        return

    errors, changes = [], {}
    if name.strip():
        changes["name"] = name.strip()
    if age.strip():
        if age.strip().isdigit() and int(age) >= 18:
            changes["age"] = int(age)
        else:
            errors.append("Age number honi chahiye aur 18+ honi chahiye.")
    if email.strip():
        if valid_email(email.strip()):
            changes["email"] = email.strip()
        else:
            errors.append("Valid email daalo.")
    if phone.strip():
        if valid_phone(phone.strip()):
            changes["Phone"] = int(phone.strip())
        else:
            errors.append("Phone 10 digits ka hona chahiye.")
    if new_pin.strip():
        if valid_pin(new_pin.strip()):
            changes["pin"] = int(new_pin.strip())
        else:
            errors.append("PIN 4 digits ka hona chahiye aur 0 se start nahi hona chahiye.")
    if errors:
        for e in errors:
            st.error(e)
        return
    if not changes:
        st.info("Koi change nahi diya gaya.")
        return
    u.update(changes)
    save(data)
    st.success("Details successfully update ho gayi ✅")
    bank_card(u)


def page_delete(data):
    page_header("Delete account", "This permanently removes your account. It can't be undone.")
    st.markdown('<div class="danger">', unsafe_allow_html=True)
    with st.form("delete"):
        acc, pin = login_fields()
        sure = st.checkbox("Haan, mujhe pata hai ye permanent hai.")
        ok = st.form_submit_button("Delete my account")
    st.markdown("</div>", unsafe_allow_html=True)
    if ok:
        u = authenticate(data, acc, pin)
        if not u:
            st.error(BAD_LOGIN)
        elif not sure:
            st.warning("Pehle confirmation box tick karo.")
        else:
            data.remove(u)
            save(data)
            st.success("Account delete ho gaya.")


# ------------------------------------------------------------------ router
PAGES = {
    "🏠  Dashboard": page_dashboard,
    "➕  Open Account": page_create,
    "💰  Deposit": page_deposit,
    "💸  Withdraw": page_withdraw,
    "🪪  Account Details": page_details,
    "✏️  Update Details": page_update,
    "🗑️  Delete Account": page_delete,
}

with st.sidebar:
    st.markdown(
        '<div class="brand"><div class="logo">🏦</div><div><div class="name">Nova Bank</div>'
        '<div class="tag">Smart banking</div></div></div>',
        unsafe_allow_html=True,
    )
    choice = st.radio("Menu", list(PAGES.keys()), label_visibility="collapsed")

PAGES[choice](load())