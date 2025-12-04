deactivate
conda deactivate
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
which python
# now show /app_whales/backend/.venv/bin/python
pip install -r requirements.txt