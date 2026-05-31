# MARISENSE v1.0.0 - Project Inventory

## Project Metadata

| Field | Value |
|-------|-------|
| Project Name | MARISENSE |
| Version | 1.0.0 |
| Release Date | May 31, 2026 |
| Author | Samir Baladi |
| Email | gitdeeper@gmail.com |
| ORCID | 0009-0003-8903-0029 |
| License | MIT |
| DOI (Zenodo) | 10.5281/zenodo.20475603 |
| DOI (Figshare) | 10.6084/m9.figshare.32525466 |
| DOI (OSF) | 10.17605/OSF.IO/72A6U |

## Repository Links

| Platform | URL |
|----------|-----|
| GitHub | https://github.com/gitdeeper13/MARISENSE |
| GitLab | https://gitlab.com/gitdeeper13/MARISENSE |
| Bitbucket | https://bitbucket.org/gitdeeper-13/MARISENSE |
| Codeberg | https://codeberg.org/gitdeeper13/MARISENSE |
| PyPI | https://pypi.org/project/marisense-engine |
| Zenodo | https://doi.org/10.5281/zenodo.20475603 |
| Figshare | https://doi.org/10.6084/m9.figshare.32525466 |
| OSF Project | https://osf.io/2wxka |
| OSF Registration | https://doi.org/10.17605/OSF.IO/72A6U |
| Website | https://marisense.netlify.app |

## Documentation

| Page | URL |
|------|-----|
| Homepage | https://marisense.netlify.app |
| Dashboard | https://marisense.netlify.app/dashboard |
| Results | https://marisense.netlify.app/results |
| Documentation | https://marisense.netlify.app/documentation |

## File Statistics

| Type | Count |
|------|-------|
| Python Files | 23 |
| Configuration Files | 8 |
| Documentation Files | 6 |
| Test Files | 4 |
| HTML Files | 4 |
| YAML Configs | 3 |
| Scripts | 3 |
| JSON Results | 3 |

## Python Modules Inventory

| Module | File | Size | Description |
|--------|------|------|-------------|
| Core | `__init__.py` | 493 B | Package entry point |
| Core | `pipeline.py` | 3.3K | Main assessment pipeline |
| Core | `mshi.py` | 3.9K | Maritime System Health Index |
| VTS | `subsystems/vts.py` | 1.8K | Vessel Traffic System |
| POS | `subsystems/pos.py` | 1.8K | Port Operations System |
| OES | `subsystems/oes.py` | 2.9K | Ocean Environmental System |
| MSS | `subsystems/mss.py` | 1.7K | Maritime Safety System |
| CIS | `subsystems/cis.py` | 1.6K | Coastal Infrastructure System |
| AI | `ai_enhancement/weight_optimizer.py` | 2.9K | AI weight optimization |
| Sensors | `sensors/ais_processor.py` | 819 B | AIS data processor |
| Sensors | `sensors/buoy_sensor.py` | 950 B | Buoy sensor processor |
| Monitoring | `monitoring/app.py` | 6.0K | Streamlit dashboard |
| Archival | `archival/writer.py` | 961 B | Data archival |
| Archival | `archival/checksum.py` | 609 B | SHA-256 checksum |
| Utils | `utils/constants.py` | 1.5K | Maritime constants |

## Test Files Inventory

| File | Tests | Description |
|------|-------|-------------|
| `test_simple.py` | 9 | Basic functionality tests |
| `test_subsystems.py` | 10 | Subsystem unit tests |
| `test_mshi.py` | 5 | MSHI composite tests |
| `test_pipeline.py` | 5 | Pipeline integration tests |
| **Total** | **29** | **All passed** |

## Configuration Files

| File | Purpose |
|------|---------|
| `pyproject.toml` | Python project configuration |
| `setup.cfg` | Setup configuration |
| `requirements.txt` | Production dependencies |
| `requirements-dev.txt` | Development dependencies |
| `.env.example` | Environment variables template |
| `.gitignore` | Git ignore rules |
| `.gitlab-ci.yml` | CI/CD pipeline |
| `.pre-commit-config.yaml` | Pre-commit hooks |
| `.readthedocs.yaml` | ReadTheDocs configuration |
| `CITATION.cff` | Citation metadata |
| `Dockerfile` | Docker container definition |
| `Makefile` | Make commands |

## Web Dashboard Files (Netlify/)

| File | Size | Description |
|------|------|-------------|
| `index.html` | ~45KB | Homepage |
| `dashboard.html` | ~47KB | Live dashboard |
| `results.html` | ~22KB | Validation results |
| `documentation.html` | ~30KB | Documentation |

## Validation Results

| Port Region | MSHI Accuracy | VTS Error | OES Error | Anomaly Detection |
|-------------|---------------|-----------|-----------|-------------------|
| Northern European | ±3.9% | ±3.4% | ±3.1% | 93.8% |
| Middle Eastern | ±4.3% | ±4.1% | ±3.8% | 91.4% |
| Island Port | ±4.7% | ±4.5% | ±4.3% | 91.1% |
| **Mean** | **±4.3%** | **±4.0%** | **±3.7%** | **92.1%** |

## Test Status

| Test Suite | Status |
|------------|--------|
| Unit Tests | ✅ 29/29 passed |
| Subsystem Tests | ✅ 10/10 passed |
| MSHI Tests | ✅ 5/5 passed |
| Pipeline Tests | ✅ 5/5 passed |

## Dependencies

### Production
- numpy >= 1.21.0
- scipy >= 1.7.0
- pandas >= 1.3.0
- matplotlib >= 3.4.0
- scikit-learn >= 1.0.0
- xgboost >= 1.5.0
- streamlit >= 1.12.0
- plotly >= 5.5.0
- pyyaml >= 5.4.0

### Development
- pytest >= 7.0.0
- pytest-cov >= 4.0.0
- black >= 22.0.0
- flake8 >= 5.0.0
- mypy >= 0.990
- sphinx >= 5.0.0

## Build & Deploy Commands

| Command | Purpose |
|---------|---------|
| `pip install marisense-engine` | Install from PyPI |
| `python -m build` | Build package |
| `twine upload dist/*` | Upload to PyPI |
| `docker build -t marisense .` | Build Docker image |
| `streamlit run marisense/monitoring/app.py` | Run dashboard |
| `pytest tests/ -v` | Run tests |

## Citation Formats

### BibTeX (Zenodo)
```bibtex
@article{baladi2026marisense,
  author    = {Samir Baladi},
  title     = {MARISENSE: Maritime Systems Intelligence},
  year      = {2026},
  doi       = {10.5281/zenodo.20475603}
}
```

BibTeX (Figshare)

```bibtex
@misc{baladi2026marisense_figshare,
  author    = {Samir Baladi},
  title     = {MARISENSE: Maritime Systems Intelligence},
  year      = {2026},
  doi       = {10.6084/m9.figshare.32525466}
}
```

BibTeX (OSF)

```bibtex
@misc{baladi2026marisense_osf,
  author    = {Samir Baladi},
  title     = {MARISENSE Framework Preregistration},
  year      = {2026},
  doi       = {10.17605/OSF.IO/72A6U}
}
```

---

Last Updated: May 31, 2026
Version: 1.0.0
Series: MARI-INTEL-01
