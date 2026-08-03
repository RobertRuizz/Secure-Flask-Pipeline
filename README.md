# Secure Flask CI/CD Pipeline

A security-focused DevSecOps project that automatically tests and scans a
containerized Python Flask application before code is merged or deployed.

## Current milestone

The first version includes:

- A small Flask API
- Basic HTTP security headers
- Automated tests with pytest
- Python static security scanning with Bandit
- A non-root Docker container
- GitHub Actions automation on pushes and pull requests

## Run locally

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
flask --app app run
```

Open `http://127.0.0.1:5000`.

### Run the checks

```powershell
pytest -q
bandit -r app.py -ll
```

### Run with Docker

```powershell
docker build -t secure-flask-pipeline .
docker run --rm -p 5000:5000 secure-flask-pipeline
```

Open `http://127.0.0.1:5000`.

## Planned security pipeline

- [x] Automated tests
- [x] Bandit Python security scan
- [ ] Semgrep static application security testing
- [ ] Gitleaks secret detection
- [ ] Dependency vulnerability scanning
- [ ] Trivy container image scanning
- [ ] Build-blocking severity policies
- [ ] Security reports and screenshots
- [ ] Architecture diagram and final project write-up

## API routes

| Route | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Health check |
