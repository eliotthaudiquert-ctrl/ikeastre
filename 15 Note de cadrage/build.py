"""Note de cadrage IKÉASTRE (cours Cadrage stratégique & roadmap, étape du 15/12).
Usage : python build.py  →  « Note de cadrage IKEA.pdf » depuis note-de-cadrage.html. Sources : SOURCES-recherche.md."""
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

if __name__ == "__main__":
    out = ICI / "Note de cadrage IKEA.pdf"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", (ICI / "note-de-cadrage.html").as_uri()], check=True, capture_output=True)
    print("PDF :", out.name)
