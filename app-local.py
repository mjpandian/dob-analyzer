import streamlit as st
import ollama
import pandas as pd
import plotly.express as px
from fpdf import FPDF
from datetime import datetime
from pydantic import BaseModel
# --- APP CONFIGURATION ---
st.set_page_config(page_title="Local Generational Identity Engine", layout="wide")

# Define exactly what you want back
class GenProfile(BaseModel):
    generation: str
    historical_milestones: list[str]
    psychological_traits: list[str]
    career_alignment: list[str]

class IdentityReport(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 15)
        self.cell(0, 10, 'Local Generational Intelligence Report', 0, 1, 'C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('helvetica', 'B', 12)
        self.set_fill_color(240, 240, 240)
        self.cell(0, 10, title, 0, 1, 'L', fill=True)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('helvetica', '', 11)
        self.multi_cell(0, 8, body)
        self.ln()

def call_local_gemma(dob):
    # Prompt with XML-style constraints
    user_prompt = f"Analyze birth date {dob}. Provide a generational profile based on Strauss-Howe theory."
    system_instruction = """
<identity>You are a Sociological Data Extractor. You strictly output factual generational analysis.</identity>
<constraints>
- NO conversational filler (e.g., "I'm happy to help").
- NO fictional characters or names.
- NO introductory or concluding remarks.
- IF birth year is 1965-1980, the generation is 'Gen X' (NOT Boomer).
- Use professional, analytical language only.
</constraints>
"""
    response = ollama.chat(
        model='gemma3:9b', # Use 12b for better instruction following
        format=GenProfile.model_json_schema(), # FORCES JSON output
        messages=[
            {'role': 'system', 'content': system_instruction},
            {'role': 'user', 'content': user_prompt}
        ],
        options={'temperature': 0.1} # Lower temperature = less "chatty"
    )
    
    # Parse the validated JSON
    return GenProfile.model_validate_json(response.message.content)

# --- MODEL INTERACTION ---
def call_local_gemma(prompt):
    # This calls the local Ollama instance
    system_instruction = """
<identity>You are a Sociological Data Extractor. You strictly output factual generational analysis.</identity>
<constraints>
- NO conversational filler (e.g., "I'm happy to help").
- NO fictional characters or names.
- NO introductory or concluding remarks.
- IF birth year is 1965-1980, the generation is 'Gen X' (NOT Boomer).
- Use professional, analytical language only.
</constraints>
"""
    response = ollama.chat(model='gemma3:1b', messages=[
        {'role': 'user', 'content': prompt},
    ])
    return response['message']['content']

# --- MAIN UI ---
st.title("🏠 Local Identity Engine (Gemma 3)")
st.info("Running locally via Ollama. No data leaves your machine.")

dob = st.date_input("Select your Date of Birth", min_value=datetime(1940, 1, 1))

if st.button("Run Local Analysis"):
    with st.spinner("Gemma 3 is processing historical data..."):
        
        # Step 1: Context Fetching
        ctx_prompt = f"Identify the generational cohort for {dob}. List 3 major historical milestones of their childhood. Output in plain text."
        context = call_local_gemma(ctx_prompt)
        
        # Step 2: Chained Analysis (Psychology & Career)
        analysis_prompt = f"Using this context: {context}. Provide a psychological profile for someone born on {dob}, including career alignments and shared generational traits. NO ASTROLOGY."
        analysis = call_local_gemma(analysis_prompt)
        
        # Step 3: Finance & Relationships
        finance_prompt = f"Based on the birth date {dob}, describe the common financial mindset and relationship communication styles for this generation."
        finance = call_local_gemma(finance_prompt)

        # --- DISPLAY ---
        t1, t2 = st.tabs(["Psychological Blueprint", "Finance & Relationships"])
        with t1:
            st.markdown(analysis)
        with t2:
            st.markdown(finance)
            # Radar chart for local visualization
            df = pd.DataFrame(dict(r=[75, 85, 50, 90, 65], theta=['Tech Savvy', 'Adaptability', 'Trust', 'Collaboration', 'Risk']))
            fig = px.line_polar(df, r='r', theta='theta', line_close=True)
            st.plotly_chart(fig)

        # --- PDF GENERATION ---
        pdf = IdentityReport()
        pdf.add_page()
        pdf.chapter_title(f"Identity Profile: {dob}")
        pdf.chapter_body(f"Generation Context:\n{context}")
        pdf.chapter_title("Detailed Analysis")
        pdf.chapter_body(analysis)
        pdf.chapter_title("Financial & Relationship Strategy")
        pdf.chapter_body(finance)
        
        pdf_output = pdf.output() # In fpdf2, .output() returns bytes by default or writes to file
        
        st.download_button(
            label="💾 Export Local PDF",
            data=bytes(pdf_output),
            file_name=f"Local_Report_{dob}.pdf",
            mime="application/pdf"
        )