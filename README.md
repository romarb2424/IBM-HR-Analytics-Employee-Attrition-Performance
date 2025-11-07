# IBM HR Analytics — Employee Attrition & Performance

This repository contains the notebook and supporting files for the IBM HR Analytics project.
The original notebook has been placed under `notebooks/`.

## Repository structure

- `data/` — data files (do NOT commit confidential/raw data; use `.gitignore` to exclude).
- `notebooks/` — Jupyter notebooks (includes the provided notebook).
- `src/` — Python package / modules.
- `models/` — saved model artifacts.
- `reports/` — generated reports, plots, and figures.
- `requirements.txt` — Python dependencies.
- `README.md`, `.gitignore`, `LICENSE` — project metadata.

## Quick start

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # or `.venv\Scripts\activate` on Windows
   pip install -r requirements.txt
   ```

2. Open the notebook:
   ```bash
   jupyter notebook notebooks/IBM-HR-Analytics-Employee-Attrition-&-Performance.ipynb
   ```

## Notes

- Remove or avoid committing sensitive data to the `data/` directory.
- Update `requirements.txt` with exact versions as needed.
