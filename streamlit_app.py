
import streamlit as st
from pathlib import Path
import time

ASSET_DIR = Path("/mnt/data/caremesh_demo")

st.set_page_config(page_title="CareMesh Prototype", layout="wide")
st.title("CareMesh Prototype – Voice-Driven Nursing Documentation")
st.sidebar.header("Scenarios")
scenario = st.sidebar.radio(
    "Choose a scenario",
    ["Vitals + Context", "Nursing Assessment", "Intake & Output"]
)

st.sidebar.markdown("---")
st.sidebar.subheader("How it works")


# Dashboard preview at top
st.subheader("Digital Twin Dashboard (preview)")


if scenario == "Vitals + Context":

    st.markdown("### Vitals + Context Demo")

    st.info("Nurse says: 'Blood pressure 120 over 80. Pulse 78. Respirations 16. Oxygen saturation 98 percent. Temperature 98.6. Patient denies pain.'")

    with st.spinner("Transcribing nurse speech..."):
        time.sleep(1.5)

    st.success("Transcript: 'blood pressure 120 over 80, pulse 78, respirations 16, oxygen saturation 98 percent, temperature 98.6, patient denies pain'")

    st.markdown("**Structured Output**")

    st.json({
        "Blood Pressure": "120/80",
        "Heart Rate": "78",
        "Respirations": "16",
        "SpO2": "98%",
        "Temperature": "98.6°F",
        "Pain": "Denies pain"
    })

else:
    elif scenario == "Nursing Assessment":

    st.subheader("Nursing Assessment Demo")

    st.write("Nurse says:")
    st.write("Patient alert and oriented times four. Lungs clear bilaterally. No edema in lower extremities. Pain two out of ten.")

    st.write("Structured Output")

    st.write("""
    Neuro: Alert and oriented x4  
    Respiratory: Lungs clear bilaterally  
    Cardiovascular: No lower extremity edema  
    Pain: 2/10
    """)

elif scenario == "Nursing Assessment":

    st.subheader("Nursing Assessment Demo")

    st.write("Nurse says:")
    st.write("Patient alert and oriented times four. Lungs clear bilaterally. No edema in lower extremities. Pain two out of ten.")

    st.write("Structured Output")

    st.write("""
    Neuro: Alert and oriented x4  
    Respiratory: Lungs clear bilaterally  
    Cardiovascular: No lower extremity edema  
    Pain: 2/10
    """)



st.markdown("---")
st.caption("This prototype is a **demo simulation**. No PHI. No real EHR connection.")
