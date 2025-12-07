# In this, We are creating a custom tool in which I am giving my own
# abbreviations to LLm and then rewrite the email

import streamlit as st
from crewai import Agent, Task, Crew, LLM

# Page setup
st.set_page_config(page_title="Email Rewriter", layout="centered")
st.title("📧 Email Rewriter with Jargon Tool")

# Sidebar for customization
with st.sidebar:
    st.header("✍️ Customize Output")
    tone = st.selectbox("Choose tone", ["Professional", "Friendly", "Assertive", "Concise"])
    temperature = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.1, 0.1)

# Input area
with st.expander("📨 Enter Your Email", expanded=True):
    original_email = st.text_area("Paste your rough email here:", height=200)

# Creating Custom tools for abbreviations and Jargons
from crewai.tools import BaseTool
class ReplaceJargonsTool(BaseTool):
    name: str = "Replace Jargons"
    description:str ="Replace jargons with more specific terms"

    def _run(self, email:str)->str:
        replacements={
            "PRX":"Project Phoenix (Internal AI revamp project)",
            "TAS":"Technical Architecture Stack",
            "DBX":"Client Database Cluster",
            "SDS":"Smart Data Syncer",
            "SYNCBOT":"Internal Standup Assistant Bot",
            "WIP":"in progress",
            "POC":"proof of concept",
            "ping":"Reach out"
        }
        suggestions=[]
        email_lower=email.lower()
        for jargon, replacement in replacements.items():
            if jargon.lower() in email_lower:
                suggestions.append(f"Consider replacing '{jargon}' with '{replacement}")
        return "\n".join(suggestions) if suggestions else "No jargon or internal abbreviations detected."
jt=ReplaceJargonsTool()

# Rewrite button
if st.button("Rewrite Email"):
    if original_email.strip() == "":
        st.warning("Please enter an email to rewrite.")
    else:
        # Initialize Claude 3 Sonnet via AWS Bedrock
        llm = LLM(
            model="anthropic.claude-3-sonnet-20240229-v1:0",
            temperature=temperature
        )

        # Create Agent
        email_assistant = Agent(
            role="Email Assistant",
            goal=f"Rewrite emails in a {tone.lower()} tone with clarity and professionalism.",
            backstory="An expert in business communication and email etiquette.",
            llm=llm,
            tools=[jt]
        )

        # Create Task
        email_task = Task(
            description=f"""Rewrite the following email in a {tone.lower()} tone. Expand abbreviations and improve clarity:
'''{original_email}'''""",
            agent=email_assistant,
            expected_output="A professionally rewritten email."
        )

        # Create Crew
        crew = Crew(
            agents=[email_assistant],
            tasks=[email_task],
            verbose=False
        )

        # Run Crew
        with st.spinner("Rewriting your email..."):
            result = crew.kickoff()

        # Display result
        with st.expander("✅ Rewritten Email", expanded=True):
            st.text_area("Your polished email:", value=result, height=200)

# looping in Priya. TAS and PRX updates are in the deck. ETA for SDS integration is Friday. Let's sync up tomorrow if syncbot allows. ping me if any blockers.

# streamlit run C:\Users\ysharma\PycharmProjects\PythonProject\CREWAI\EmailRewriterwithTool.py