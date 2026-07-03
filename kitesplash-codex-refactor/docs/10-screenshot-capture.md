# Capture the Existing Wix Site

Run this on a machine with normal internet access:

```bash
python -m venv .venv
source .venv/bin/activate
pip install playwright
playwright install chromium
python current-site/capture_site.py
```

The script captures desktop and mobile full-page screenshots and extracts page metadata. Review cookie banners and dynamic elements before treating captures as the final baseline.
