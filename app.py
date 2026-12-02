import streamlit as st
from groq import Groq
st.set_page_config(page_title ="AI_Interview_Assistant")
st.title("AI_Interview_Assistant")
st.caption("Created by Navaneetha Krishnan K")
role = st.selectbox("Job Role", ["Software Engineer", "Data Scientist", "Product Manager"])
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key =key)
prompt="Genrate 5 interview questions for the role of" + role

if st.button("Genrate response"):
  response=client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[{
        "role":"system",
        "content":"you are an experienced  Technical Interviewer"
    },
              {"role" : "user", "content" : prompt}],
    temperature=0.7)
 
  output =response.choices[0].message.content
  st.write(output)
               
