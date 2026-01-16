import streamlit as st
import ollama
import json
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime
from engine import get_chinese_zodiac, get_numerology # Ensure these exist in engine.py


def repair_json(raw_json):
    """Simple fix for truncated JSON strings."""
    raw_json = raw_json.strip()
    if not raw_json.endswith('"}'):
        # If it's missing the closing parts, try to add them
        if not raw_json.endswith('"'):
            raw_json += '"'
        if not raw_json.endswith('}'):
            raw_json += '}'
    return raw_json    

# --- 1. CONSOLIDATED DATA SCHEMA ---
class HolisticAnalysis(BaseModel):
    report_title: str = Field(description="Poetic title of the report")
    section_1_pythagorean: str = Field(description="Numerical Blueprint details")
    section_2_vedic: str = Field(description="Cosmic Blueprint details")
    section_3_chinese: str = Field(description="Elemental Blueprint details")
    section_4_synthesis: str = Field(description="The Holistic Synthesis summary")
    section_5_unified_theme: str = Field(description="The Grand Unified Theme")

# --- 2. APP UI ---
st.set_page_config(page_title="Global Soul Architect", page_icon="☸️")
st.title("☸️ Global Soul Architect")

with st.sidebar:
    st.header("Birth Details")
    name = st.text_input("Full Birth Name")
    dob = st.date_input("Date of Birth", value=datetime(1990, 1, 1))
    location = st.text_input("Birth Location", "London, UK")
    manual_moon = st.selectbox("Vedic Moon Sign", ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"])

if st.button("Generate Holistic Life Analysis"):
    if name and dob:
        # Step 1: Pre-calculate values
        lp_num, exp_num = get_numerology(name, dob)
        chinese_zodiac = get_chinese_zodiac(dob.year)
        
        # Step 2: The Multi-System Master Prompt (Explicit JSON instruction added)
        full_prompt = f"""
        Profile: {name}, born {dob}, Location: {location}.
        Systems: LP {lp_num}, EXP {exp_num}, Chinese {chinese_zodiac}, Vedic Moon {manual_moon}.

        TASK: Complete all 5 sections of the report. 
        MANDATORY: You must provide substantial text for every single field in the JSON. 
        
        Section 1: Detailed Numerology analysis for LP {lp_num}.
        Section 2: Vedic insights for {manual_moon}.
        Section 3: Chinese Bazi for {chinese_zodiac}.
        Section 4: Synergy of all 3.
        Section 5: Final soul mission.

        RETURN ONLY VALID JSON matching this schema.
        """

        with st.spinner("Synthesizing... this may take 30-60 seconds..."):
            try:
                response = ollama.chat(
                        model='gemma3:1b',
                        format=HolisticAnalysis.model_json_schema(),
                        messages=[
                            {'role': 'system', 'content': "You are a concise mystic. Respond ONLY with JSON. Use short bullet points (max 2 per section) to avoid cutting off."},
                            {'role': 'user', 'content': full_prompt}
                        ],
                        options={
                            'num_predict': 1500, # Force a limit so it doesn't try to write a novel
                            'temperature': 0.1    # Low temperature prevents "rambling"
                        }
                )
                    
                raw_content = response['message']['content']
                    
                    # USE THE LIBRARY HERE:
                    # This library is much smarter than a simple string append
                repaired_json_str = repair_json(raw_content) 
                    
                    # Validate through Pydantic
                data = HolisticAnalysis.model_validate_json(repaired_json_str)



                # Use it like this:
                clean_res = repair_json(response['message']['content'])
                data = HolisticAnalysis.model_validate_json(clean_res)

                #data = HolisticAnalysis.model_validate_json(res_content)

                # --- UI DISPLAY ---
                st.header(f"✨ {data.report_title}")

                with st.expander("🔢 Section 1: The Numerical Blueprint", expanded=True):
                    st.markdown(data.section_1_pythagorean)

                with st.expander("🪐 Section 2: The Cosmic Blueprint (Vedic)"):
                    st.markdown(data.section_2_vedic)

                with st.expander("🐉 Section 3: The Elemental Blueprint (Chinese)"):
                    st.markdown(data.section_3_chinese)

                st.subheader("🔗 Section 4: Holistic Synthesis")
                st.info(data.section_4_synthesis)

                st.success(f"🎯 **Section 5: Grand Unified Theme**\n\n{data.section_5_unified_theme}")

            except Exception as e:
                st.error(f"Synthesis failed: {e}")
                # Debugging: show the raw output to see why it failed
                with st.expander("View Raw Cosmic Signal (Debug)"):
                    st.code(response['message']['content'])
    else:
        st.warning("Please enter all birth details.")

    

