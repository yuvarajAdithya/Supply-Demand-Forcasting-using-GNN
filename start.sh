#!/usr/bin/env bash
# Optional startup helper for hosts that run this script
# Install requirements (Streamlit Cloud does this automatically, but this is handy for Render)
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Ensure models dir exists
mkdir -p models

# If you host model externally and set MODEL_URL as an environment variable / secret,
# this will attempt to download it at startup (example for public URL):
if [ ! -f "models/supply_chain_gnn.pth" ] && [ ! -z "$MODEL_URL" ] ; then
  echo "Downloading model from $MODEL_URL"
  python - <<'PY'
import os
import requests
url = os.environ.get('MODEL_URL')
if url:
    r = requests.get(url, stream=True)
    open('models/supply_chain_gnn.pth','wb').write(r.content)
PY
fi

# Start Streamlit
python -m streamlit run streamlit_app/app.py --server.headless true
