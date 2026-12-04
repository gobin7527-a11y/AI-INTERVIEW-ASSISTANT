
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Interview Assistant")
st.caption("Created by Gobinath S")

# SIDEBAR
with st.sidebar:
    st.title("My Dashboard")

    with st.expander("👤 My Profile"):
        name = st.text_input("Name")
        year = st.text_input("Year")
        college = st.text_input("College")
        intro = st.text_area("Self Introduction")

    with st.expander("📚 Project Description"):
        project_title = st.text_input("Project Title")
        project_description = st.text_area("Project Description")

# JOB ROLE
role = st.selectbox(
    "Job Role",
    ["Software Engineer", "Data Scientist", "Product Manager"]
)

# DIFFICULTY
difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

# MODEL SELECTION
model_option = st.radio(
    "Select AI Model",
    ["OpenAI Model 1", "OpenAI Model 2", "Qwen Model"]
)

models = {
    "OpenAI Model 1": "openai/gpt-oss-20b",
    "OpenAI Model 2": "openai/gpt-oss-120b",
    "Qwen Model": "qwen/qwen3.8-27b"
}

selected_model = models[model_option]

# GROQ CLIENT
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# GENERATE BUTTON
if st.button("Generate Response"):

    prompt = f"""
    Generate 5 interview questions.

    Job Role: {role}
    Difficulty: {difficulty}

    Candidate Name: {name}
    Year: {year}
    College: {college}
    Self Introduction: {intro}

    Project Title: {project_title}
    Project Description: {project_description}

    Generate questions suitable for the selected
    job role and difficulty level.
    """

    try:
        # LOADING SPINNER
        with st.spinner("Generating response..."):

            response = client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an experienced technical interviewer."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success("Response generated successfully!")
        st.subheader("Interview Questions")
        st.write(output)

    except Exception as e:
        st.error(f"Error: {e}")

               
