import streamlit as st
import google.generativeai as genai
import datetime


# 1. Setup API Key
st.set_page_config(page_title="Generational Blueprint", layout="wide")
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    st.title("📂 Generational Identity Engine")
    st.write("Analyze your life through the lens of sociology, not astrology.")

    # 2. User Input
    dob = st.date_input("Select your Date of Birth", min_value=datetime.date(1940, 1, 1))
    
    if st.button("Generate My Blueprint"):
        with st.spinner("Analyzing historical and psychological data..."):
            # The Lead Prompt (Context Fetcher)
            prompt = f"""
            Analyze a person born on {dob}. Identify their generational cohort 
            and 3 major economic shifts they witnessed by age 20. 
            Focus on shared influences and formative environments. 
            Avoid all astrology. Return results in clear sections.
            """
            
            response = model.generate_content(prompt)
            
            # 3. Display Results in Interactive Tabs
            tab1, tab2, tab3 = st.tabs(["Childhood", "Career", "Finance"])
            
            with tab1:
                st.subheader("Formative Environment")
                st.write(response.text)

            with tab2:
                st.info("Aligning your generational strengths with modern industries...")
                # You would add the Career Master Prompt here similarly
            
            # 4. PDF Export Placeholder
            st.download_button(
                label="Download Full PDF Report",
                data="[This would be the PDF byte data]",
                file_name=f"Identity_Report_{dob}.pdf",
                mime="application/pdf"
            )
else:
    st.warning("Please enter your API key in the sidebar to begin.")