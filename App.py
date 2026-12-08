import streamlit as st
import re

st.set_page_config(page_title="Mzansi Scam Hunter", page_icon="🛡️")

st.title("🛡️ Mzansi & Global Scam Hunter")
st.write("Paste any suspicious SMS, WhatsApp message, or job offer below to check if it is a scam.")

message = st.text_area("Paste message here:", height=150)

if st.button("Scan Message Now"):
    if not message.strip():
        st.warning("Please paste a message first!")
    else:
        score = 0
        reasons = []
        msg_lower = message.lower()

        urgency_words = [
            "urgent", "suspended", "24 hours", "immediately", "blocked", 
            "unclaimed", "winner", "congratulations", "arrest", "warrant",
            "sars", "capitec", "fnb", "absa", "standard bank", "nedbank", 
            "post office", "ewallet", "accidentally sent", "irs", "fedex"
        ]
        for word in urgency_words:
            if word in msg_lower:
                score += 20
                reasons.append(f"Suspicious keyword found: '{word}'")

        urls = re.findall(r'(https?://\S+|www\.\S+)', msg_lower)
        if urls:
            score += 30
            reasons.append(f"Contains a link: {urls[0]}")
            for url in urls:
                if any(short in url for short in ["bit.ly", "tinyurl", "ngrok", ".xyz", ".top", ".site"]):
                    score += 40
                    reasons.append("High-risk or shortened web link detected.")

        if any(secret in msg_lower for secret in ["otp", "pin", "password", "cvv", "deposit", "fee", "send it back"]):
            score += 35
            reasons.append("Asks for sensitive info (PIN/OTP) or money transfer.")

        score = min(score, 100)

        st.subheader(f"Risk Score: {score}%")
        if score >= 60:
            st.error("🚨 HIGH RISK: LIKELY A SCAM! Do not click any links or send money.")
        elif score >= 30:
            st.warning("⚠️ CAUTION: SUSPICIOUS MESSAGE. Double-check before replying.")
        else:
            st.success("✅ LOW RISK: No obvious scam triggers found.")

        if reasons:
            st.write("**Why this was flagged:**")
            for r in reasons:
                st.write(f"- {r}")
