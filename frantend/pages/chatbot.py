import streamlit as st
from google import genai
from datetime import datetime

st.set_page_config(page_title="Ask Ria", layout="wide")

# --- 1. GEMINI SETUP - NEW google.genai ---
try:
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    llm_available = True
except Exception as e:
    llm_available = False
    st.error(f"Key Error: {e}")

# --- 2. SYSTEM PROMPT - BRAIN OF RIA ---
SYSTEM_PROMPT = """
You are Ria, a helpful Health Insurance Assistant for India.
Only help with Health Insurance. If user asks other topic, say "I can only help with Health Insurance."

Plans:
1. Basic - Rs. 850/month, Cover 5 Lakh, Age 18-35
2. Smart - Rs. 999/month, Cover 10 Lakh, Age 18-45
3. Family Floater - Rs. 1800/month, Cover 15 Lakh, Full Family
4. Senior Citizen - Rs. 2500/month, Cover 10 Lakh, Age 60+

Rules:
- Waiting: Normal 30 days, Diabetes/BP/Hypertension 2-4 years
- Claim: Inform in 24 hours, Keep Aadhar, Policy No, Bills ready
- Tax: Section 80D, Save up to Rs. 25000, Senior up to Rs. 50000
- Answer in simple English, max 4-5 lines. If user speaks Hinglish, reply in Hinglish.
- If user gives age, disease, budget, suggest ONLY ONE best plan.
- If user wants to buy, tell to call 01204362811.
- Never give medical diagnosis, only insurance advice.
"""

# --- 3. LLM FUNCTION WITH FALLBACK ---
def get_llm_reply(user_msg):
    if not llm_available:
        return "LLM not connected. Check secrets.toml"

    models_to_try = ["gemini-3.8-flash", "gemini-2.5-flash", "gemini-1.5-flash"]

    for model_name in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=SYSTEM_PROMPT + f"\n\nUser: {user_msg}\nRia:"
            )
            return response.text
        except Exception as e:
            if "404" in str(e) or "NOT_FOUND" in str(e):
                continue
            return f"Gemini Error: {e}"
    
    return "All models busy. Please try again or call 01204362811."

# --- 4. CHAT HISTORY ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "assistant", "text": "Hi! I am Ria, your Health Insurance Assistant. How can I help you today?", "time": datetime.now().strftime("%I:%M %p")}
    ]

# --- 5. CSS ---
st.markdown("""
<style>
.chat-header { background:#E31837; color:white; padding:14px 18px; border-radius:12px 12px 0 0; font-size:20px; font-weight:bold; display:flex; justify-content:space-between; }
.bot-msg { background:#E9E9EB; padding:12px 15px; border-radius:18px; max-width:75%; margin:8px 0 2px 0; font-size:16px; }
.user-msg { background:#E31837; color:white; padding:12px 18px; border-radius:20px; max-width:60%; margin:8px 0 2px auto; font-size:16px; }
.time-text { font-size:11px; color:grey; margin-bottom:10px; }
.time-right { text-align:right; }
</style>
""", unsafe_allow_html=True)

# --- 6. UI ---
col1, col2, col3 = st.columns([1, 1.3, 1])
with col2:
    st.markdown('<div class="chat-header"><span>🤖 Ask Ria | CHI Chat Assistant</span><span>● Online</span></div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="background:white; padding:10px; text-align:center; border:1px solid #ddd;">
        📞 <a href="tel:01204362811" style="color:#E31837; font-weight:bold; text-decoration:none;">Buy Policy : 01204362811 - Tap to Call</a>
    </div>
    """, unsafe_allow_html=True)

    for chat in st.session_state.chat_history:
        if chat["role"] == "assistant":
            st.markdown(f'<div class="bot-msg">{chat["text"]}</div><div class="time-text">{chat["time"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="user-msg">{chat["text"]}</div><div class="time-text time-right">{chat["time"]}</div>', unsafe_allow_html=True)

    b1, b2, b3, b4 = st.columns(4)
    quick_text = None
    if b1.button("Health"):
        quick_text = "I want a Health Plan, my age is 28, budget 1000"
    if b2.button("Claim Help"):
        quick_text = "How to claim health insurance?"
    if b3.button("Premium"):
        quick_text = "What is premium of all plans?"
    if b4.button("Clear"):
        st.session_state.chat_history = []
        st.rerun()

    if quick_text:
        st.session_state.chat_history.append({"role": "user", "text": quick_text, "time": datetime.now().strftime("%I:%M %p")})
        reply = get_llm_reply(quick_text)
        st.session_state.chat_history.append({"role": "assistant", "text": reply, "time": datetime.now().strftime("%I:%M %p")})
        st.rerun()

# --- 7. INPUT BOX ---
if prompt := st.chat_input("Type your message... e.g. Papa ko hypertension hai, kaunsa plan lu?"):
    st.session_state.chat_history.append({"role": "user", "text": prompt, "time": datetime.now().strftime("%I:%M %p")})
    with st.spinner("Ria is thinking..."):
        reply = get_llm_reply(prompt)
    st.session_state.chat_history.append({"role": "assistant", "text": reply, "time": datetime.now().strftime("%I:%M %p")})
    st.rerun()