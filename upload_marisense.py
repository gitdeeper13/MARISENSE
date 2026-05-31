#!/usr/bin/env python3

"""MARISENSE v1.0.0 Upload - PyPI"""

import requests
import hashlib
import os
import glob

TOKEN = "YOUR_PYPI_TOKEN_HERE"

print("="*60)
print("🌊 MARISENSE v1.0.0 Upload - PyPI")
print("="*60)
print("Maritime Systems Intelligence Framework")
print("Independent Subsystem Modeling with AI-Enhanced Aggregation")
print("MARI-INTEL-01 · Version 1.0.0 · May 2026")
print("="*60)

# قراءة README.md
try:
    with open('README.md', 'r', encoding='utf-8') as f:
        readme = f.read()
    print(f"\n📄 README.md: {len(readme)} characters")
except FileNotFoundError:
    print("\n⚠️ README.md not found, using fallback description")
    readme = """MARISENSE: Maritime Systems Intelligence Framework — Independent Subsystem Modeling with AI-Enhanced Aggregation.

Five independent maritime subsystems: Vessel Traffic System (VTS), Port Operations System (POS), Ocean Environmental System (OES), Maritime Safety System (MSS), and Coastal Infrastructure System (CIS). Each subsystem is modeled independently and aggregated into the Maritime System Health Index (MSHI) with AI serving strictly as an optimization and enhancement layer.

Features:
- VTS: Vessel Traffic System with AIS macroscopic flow model
- POS: Port Operations System with queuing theory efficiency
- OES: Ocean Environmental System with wave/current/wind scoring
- MSS: Maritime Safety System with ALARP risk assessment
- CIS: Coastal Infrastructure System with PIANC condition rating
- AI-assisted dynamic weight calibration (Σwᵢ = 1.0)
- Mahalanobis anomaly detection (92.1% sensitivity)
- Four-level governance thresholds (MSHI ≥ 0.85, 0.70, 0.55)
- Real-time monitoring dashboard"""

# البحث عن ملفات التوزيع
wheel_files = glob.glob("dist/*.whl")
tar_files = glob.glob("dist/*.tar.gz")

if not wheel_files and not tar_files:
    print("\n❌ No distribution files found. Building package...")
    os.system("python -m build")
    
    wheel_files = glob.glob("dist/*.whl")
    tar_files = glob.glob("dist/*.tar.gz")

print(f"\n📦 Distribution files:")
for f in wheel_files + tar_files:
    print(f"   • {os.path.basename(f)}")

upload_success = False

for filepath in wheel_files + tar_files:
    filename = os.path.basename(filepath)
    print(f"\n📤 Uploading: {filename}")

    # تحديد نوع الملف
    if filename.endswith('.tar.gz'):
        filetype = 'sdist'
        pyversion = 'source'
    else:
        filetype = 'bdist_wheel'
        pyversion = 'py3'

    # حساب الهاشات
    with open(filepath, 'rb') as f:
        content = f.read()
    md5_hash = hashlib.md5(content).hexdigest()
    sha256_hash = hashlib.sha256(content).hexdigest()

    # بيانات الرفع لـ MARISENSE
    data = {
        ':action': 'file_upload',
        'metadata_version': '2.1',
        'name': 'marisense-engine',
        'version': '1.0.0',
        'filetype': filetype,
        'pyversion': pyversion,
        'md5_digest': md5_hash,
        'sha256_digest': sha256_hash,
        'description': readme,
        'description_content_type': 'text/markdown',
        'author': 'Samir Baladi',
        'author_email': 'gitdeeper@gmail.com',
        'license': 'MIT',
        'summary': 'MARISENSE: Maritime Systems Intelligence Framework — Independent Subsystem Modeling with AI-Enhanced Aggregation for Maritime System Health Index',
        'home_page': 'https://marisense.netlify.app',
        'requires_python': '>=3.9',
        'keywords': 'maritime-systems, vessel-traffic, port-operations, ocean-environment, maritime-safety, coastal-infrastructure, maritime-health-index, ais'
    }

    # رفع الملف
    try:
        with open(filepath, 'rb') as f:
            response = requests.post(
                'https://upload.pypi.org/legacy/',
                files={'content': (filename, f, 'application/octet-stream')},
                data=data,
                auth=('__token__', TOKEN),
                timeout=90,
                headers={'User-Agent': 'MARISENSE-Uploader/1.0.0'}
            )

        print(f"   Status: {response.status_code}")

        if response.status_code == 200:
            print("   ✅✅✅ SUCCESS!")
            upload_success = True
        else:
            print(f"   ❌ Error: {response.text[:300]}")
    except Exception as e:
        print(f"   ❌ Exception: {str(e)}")

print("\n" + "="*60)
if upload_success:
    print("✅ MARISENSE v1.0.0 uploaded successfully!")
    print("🔗 https://pypi.org/project/marisense-engine/1.0.0/")
else:
    print("⚠️ Upload completed with some issues.")
    print("🔗 https://pypi.org/project/marisense-engine/")
print("="*60)

print("\n📦 Install MARISENSE:")
print("   pip install marisense-engine")
print("")
print("📖 Documentation:")
print("   https://marisense.netlify.app")
print("")
print("📊 Governance Dashboard:")
print("   https://marisense.netlify.app/dashboard")
print("")
print("🔬 Cite:")
print("   DOI: 10.5281/zenodo.20475603")
print("   Figshare: 10.6084/m9.figshare.32525466")
print("   OSF: 10.17605/OSF.IO/72A6U")
