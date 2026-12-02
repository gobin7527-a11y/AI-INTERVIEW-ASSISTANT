import streamlit as st
from groq import Groq
st.set_page_config(page_title="ai_interview_assist") 
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by GOBINATH S")
role=st.selectbox("job role",["python developer","data analyst","full stack developer"])
key=st.secrets("GROQ_API_KEY")
client=Groq(api_key=key)
if st.button("generate response"):
