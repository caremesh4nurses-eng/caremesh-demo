
import streamlit as st
from pathlib import Path
import time

ASSET_DIR = Path("/mnt/data/caremesh_demo")

st.set_page_config(page_title="CareMesh Prototype", layout="wide")
st.title("CareMesh Prototype – Ambient Nursing Documentation")

st.sidebar.header("Scenarios")
scenario = st.sidebar.radio("Choose a scenario", ["Admission Assessment", "Code Blue"], index=0)

st.sidebar.markdown("---")
st.sidebar.subheader("How it works")
st.sidebar.image(ASSET_DIR / "core_flow.png", caption="Nurse → AI → Digital Twin → EHR")

# Dashboard preview at top
st.subheader("Digital Twin Dashboard (preview)")
st.image(ASSET_DIR / "dashboard_mock.png", use_column_width=True)

if scenario == "Admission Assessment":
    st.markdown("### Admission Assessment Demo")
    st.info("Nurse says: *'I'm starting admission assessment. Lungs clear, no edema.'*")
    with st.spinner("Transcribing nurse speech with ASR..."):
        time.sleep(1.5)
    st.success("Transcript: 'lungs clear, no edema'")

    st.markdown("**Clinical NLP Mapping → Structured Data**")
    st.json({
        "Respiratory": "Clear",
        "Cardiovascular": "No edema"
    })

    st.markdown("**Flowsheet / Note Draft**")
    st.code("""Assessment:\n- Respiratory: Clear\n- Cardiovascular: No peripheral edema\nNarrative: Admission assessment performed. Patient denies SOB or chest pain.""", language="markdown")

    st.success("Nurse taps ✔ Accept. Entries sent to EHR via FHIR/HL7.")

    st.caption("Mock EHR flowsheet is simulated for demo purposes.")

else:
    st.markdown("### Code Blue Demo")
    st.warning("CareMesh switches to Code Mode: prioritizing rapid interventions + timestamps.")
    st.image(ASSET_DIR / "code_blue_timeline.png", caption="Real-time auto-logging of events")
    st.success("Post-event: Recorder taps Review & Attest. Structured code report is filed to EHR.")

st.markdown("---")
st.caption("This prototype is a **demo simulation**. No PHI. No real EHR connection.")
