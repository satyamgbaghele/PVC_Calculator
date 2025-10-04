# PVC Calculator (Streamlit)

This repository contains a Streamlit app to calculate PVC production metrics.

Run locally:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app_streamlit.py
```

Deploy to Streamlit Community Cloud:

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click "New app" → Deploy from GitHub.
3. Select repository `satyamgbaghele/PVC_Calculator`, branch `main`, and file `app_streamlit.py`.
4. Click Deploy.

Notes:
- `runtime.txt` pins the Python version used by some hosts.
- `requirements.txt` pins Streamlit.
