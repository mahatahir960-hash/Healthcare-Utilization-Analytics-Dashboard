# healthcare-utilization-dashboard

Explore healthcare utilization through an interactive dashboard.

## What it demonstrates
A focused, runnable proof of concept aligned with data science, analytics, and model governance. Uses **synthetic data only**; no employer data, private datasets, or claims of production deployment.

## Setup
```bash
python -m venv .venv
# Activate your virtual environment, then:
pip install -r requirements.txt
```

## Run
```bash
streamlit run src/main.py
```

## Tests
```bash
python -m pytest -q
```

## Notes
- Reproducible examples use fixed random seeds where applicable.
- This is a portfolio-sized baseline. Adapt the schema, thresholds, validation, and deployment controls before real-world use.
- All examples are illustrative, not clinical or financial advice.
