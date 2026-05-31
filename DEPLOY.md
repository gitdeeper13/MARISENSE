
MARISENSE Deployment Guide

Local Deployment

```bash
# Clone repository
git clone https://github.com/gitdeeper13/MARISENSE.git
cd MARISENSE

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Run pipeline
python -m marisense.pipeline

# Launch dashboard
streamlit run marisense/monitoring/app.py
```

Docker Deployment

```bash
docker build -t marisense:latest .
docker run -p 8000:8000 -p 8501:8501 marisense:latest
```

PyPI Package

```bash
pip install marisense-engine
```

