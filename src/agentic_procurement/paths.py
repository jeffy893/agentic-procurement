"""Central file locations so scripts work from any working directory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"
AUDIT_DIR = OUTPUT_DIR / "audits"
REPORT_DIR = OUTPUT_DIR / "reports"
DOCS_IMAGES = ROOT / "docs" / "images"

RAW_MATERIALS = DATA_DIR / "raw_materials.json"

for _d in (DATA_DIR, AUDIT_DIR, REPORT_DIR):
    _d.mkdir(parents=True, exist_ok=True)
