# Streamlit Cloud Deployment

Use the repository contents exactly at the GitHub repository root. The important rule is that `requirements.txt` must be committed beside `app.py`.

```text
indian-crop-optimization-production/
├── app.py
├── requirements.txt
├── runtime.txt
├── assets/
├── dashboard_pages/
├── data/
├── models/
├── src/
└── ...
```

## Fix `ModuleNotFoundError: joblib`

1. Confirm GitHub contains `requirements.txt` in the same directory as `app.py`.
2. Confirm the file contains `joblib==1.5.3` and `scikit-learn==1.8.0`.
3. Do not deploy only `app.py`; commit the complete project contents.
4. In Streamlit Community Cloud, select `app.py` as the entrypoint and Python 3.12 for this project.
5. Reboot the app after correcting dependencies so the environment is rebuilt.

If a stale `uv.lock`, `Pipfile`, or `environment.yml` exists in the GitHub repository, remove it unless it is intentionally the dependency source. Keeping a single dependency declaration prevents Streamlit from selecting an unintended package manager file.

## Local verification

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -c "import joblib, sklearn, streamlit; print(joblib.__version__)"
streamlit run app.py
```

Linux/macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
python -c "import joblib, sklearn, streamlit; print(joblib.__version__)"
streamlit run app.py
```
