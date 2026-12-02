import streamlit as st
from groq import Groq
st.set_page_config(page_title="ai_interview_assist") 
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by GOBINATH S")
role=st.selectbox("job role",["python developer","data analyst","full stack developer"])
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt="generate 5 interview question for the role of "+role
if st.button("generate response"):
     response=client.chat.completions.create(
     model="openai/gpt-oss-120b",
     messages=[{
        "role":"system",
        "content":"you are a 10 years experienced technical interviewer"
    },
                {
        "role":"user",
        "content":prompt
    }],
    temperatur=0.7)
  
     output=response.choices[0].message.content

     st.write(output)

               
