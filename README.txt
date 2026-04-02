
# CareMesh Prototype – Quick Start

This folder contains a **demo simulation** of the CareMesh concept. It uses Streamlit to showcase two scenarios:
- Admission Assessment (voice → structured data → digital twin → EHR)
- Code Blue Timeline (real-time auto-logging → review & attest)

## What's inside
- `core_flow.png` – Architecture flow.
- `dashboard_mock.png` – Digital Twin UI mock.
- `vitals_trend.png` – 24h vitals graph.
- `code_blue_timeline.png` – Code Blue event log.
- `streamlit_app.py` – Streamlit demo app.

## How to run locally
1. Install Python 3.9+
2. `pip install streamlit`
3. Run: `streamlit run streamlit_app.py`
4. Open the local URL shown in your terminal.

## Notes
- This is a **visual prototype**; no real EHR integration.
- For speech-to-text, you can later add OpenAI Whisper or Azure Speech SDK.
- Replace images and JSON stubs with real outputs as you build.

— CareMesh
