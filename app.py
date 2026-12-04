
import streamlit as st
from groq import Groq

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI_INTERVIEW_ASSISTANT",
    page_icon="💛",
    layout="wide"
)

# SIDEBAR
with st.sidebar:

    with st.expander("👤 Your Profile", expanded=True):

        st.markdown("### Name: GOBINATH S")
        st.markdown("### Age: 20 😎")
        st.markdown("### College:")
        st.write("Sethu Institute of Technology")

        st.markdown("### Year: 3rd Year")
        st.markdown("### Intro: 👌")

        st.write(
            "Hello, my name is Gobinath S. "
            "I am currently pursuing my B.Tech in "
            "Artificial Intelligence and Data Science "
            "at Sethu Institute of Technology. "
            "I am interested in software development "
            "and artificial intelligence."
        )

    with st.expander("📋 Project_Description", expanded=True):

        st.markdown("### Title:")
        st.write("AI_INTERVIEW_ASSISTANT")

        st.markdown("### Explanation:")

        st.write(
            "AI Interview Assistant is an AI-powered "
            "application designed to help students "
            "prepare for job interviews. It generates "
            "interview questions based on the selected "
            "job role and difficulty level. It uses AI "
            "models such as OpenAI and Qwen to generate "
            "intelligent interview questions. It helps "
            "students improve their technical knowledge, "
            "communication skills and interview confidence."
        )

    # MODEL SELECTION
    st.markdown("### AI_MODEL 🤖")

    model_option = st.radio(
        "Choose Model",
        [
            "OPEN_AI_1",
            "OPEN_AI_2",
            "QWEN_AI"
        ],
        label_visibility="collapsed"
    )

# MAIN PAGE
st.markdown(
    "<h1 style='text-align:center;'>"
    "AI_INTERVIEW_ASSISTANT 💛"
    "</h1>",
    unsafe_allow_html=True
)

st.caption("Gobinath S")

st.write("")

# JOB ROLE
role = st.selectbox(
    "JOB_ROLE 😎",
    [
        "Python Developer",
        "Software Engineer",
        "Data Scientist",
        "AI Engineer",
        "Web Developer",
        "Machine Learning Engineer"
    ]
)

# DIFFICULTY LEVEL
level = st.selectbox(
    "Level 🧑‍💻",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# MODEL MAPPING
models = {
    "OPEN_AI_1": "openai/gpt-oss-20b",
    "OPEN_AI_2": "openai/gpt-oss-120b",
    "QWEN_AI": "qwen/qwen3-32b"
}

selected_model = models[model_option]

# API KEY
try:
    client = Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )

except Exception:
    st.error("Please configure your GROQ_API_KEY in Secrets.")

    st.stop()

# GENERATE RESPONSE
if st.button("Generate response"):

    prompt = f"""
    Generate 5 interview questions.

    Candidate Name: GOBINATH S
    Candidate Age: 20
    College: Sethu Institute of Technology

    Job Role: {role}
    Difficulty Level: {level}

    Project: AI Interview Assistant

    Generate 5 interview questions according
    to the selected job role and difficulty.

    Give simple and clear questions.
    """

    try:

        with st.spinner("Generating response..."):

            response = client.chat.completions.create(

                model=selected_model,

                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an experienced "
                            "technical interviewer."
                        )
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
