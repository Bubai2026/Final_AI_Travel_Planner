import os

import streamlit as st

from src.agent import build_agent

st.set_page_config(page_title="AI Travel Planner", page_icon="✈️")
st.title("✈️ Agentic AI Travel Planner")
st.caption("Cities: Delhi, Mumbai, Kolkata, Bengaluru, Goa, Jaipur, Kochi, Varanasi. "
           "Hotel and flight data are synthetic.")


def get_api_key() -> str | None:
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        return os.getenv("GROQ_API_KEY")


api_key = get_api_key()
if not api_key:
    st.error("Add GROQ_API_KEY to .streamlit/secrets.toml or your environment.")
    st.stop()

if st.sidebar.button("New trip"):
    st.session_state.messages = []
messages = st.session_state.setdefault("messages", [])

for m in messages:
    st.chat_message(m["role"]).markdown(m["content"])

if prompt := st.chat_input("e.g. 3 days in Goa from Kolkata, beaches, hotel under 4000"):
    messages.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Planning..."):
                result = build_agent(api_key).invoke({"messages": messages},
                                                     {"recursion_limit": 20})
            answer = result["messages"][-1].content
            st.markdown(answer)
            messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            messages.pop()
            st.error(f"Request failed: {e}")
