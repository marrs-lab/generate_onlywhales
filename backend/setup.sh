deactivate
rm -rf .venv
python -m venv .venv
source .venv/bin/activate
which python
# Should now show /path/to/backend/.venv/bin/python
pip install -r requirements.txt