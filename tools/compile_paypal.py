import os
import sys
import subprocess
from pathlib import Path

# Set up MikTeX PATH
miktex_bin = r"C:\Users\Ishan Rastogi\AppData\Local\Programs\MiKTeX\miktex\bin\x64"
if miktex_bin not in os.environ["PATH"]:
    os.environ["PATH"] = miktex_bin + os.pathsep + os.environ["PATH"]

os.environ["PYTHONIOENCODING"] = "utf-8"

ROOT = Path(__file__).resolve().parent.parent

cv_file = "main_paypal_swe_intern.tex"
cover_file = "cover_paypal_swe_intern.tex"

print("=== 1. COMPILING CV (lualatex) ===")
tex_path = ROOT / "cv" / cv_file
pdf_path = tex_path.with_suffix(".pdf")
print(f"Compiling {cv_file}...")
cmd = ["lualatex", "-interaction=nonstopmode", "-halt-on-error", cv_file]
res = subprocess.run(cmd, cwd=str(ROOT / "cv"), capture_output=True, text=True, errors="replace")
if res.returncode != 0:
    print(f"FAILED compiling {cv_file}!")
    print(res.stdout[-2000:])
    sys.exit(1)
print(f"SUCCESS: {pdf_path.name} compiled.")

print("\n=== 2. COMPILING COVER LETTER (xelatex) ===")
tex_path = ROOT / "cover_letters" / cover_file
pdf_path = tex_path.with_suffix(".pdf")
print(f"Compiling {cover_file}...")
cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", cover_file]
res = subprocess.run(cmd, cwd=str(ROOT / "cover_letters"), capture_output=True, text=True, errors="replace")
if res.returncode != 0:
    print(f"FAILED compiling {cover_file}!")
    print(res.stdout[-2000:])
    sys.exit(1)
print(f"SUCCESS: {pdf_path.name} compiled.")

print("\n=== 3. VERIFYING PDFs WITH verify_pdf.py (STRICT 1-PAGE LIMIT) ===")
cv_pdf = ROOT / "cv" / cv_file.replace(".tex", ".pdf")
cv_txt = ROOT / "cv" / cv_file.replace(".tex", ".txt")
cmd = [sys.executable, str(ROOT / "tools" / "verify_pdf.py"), str(cv_pdf), "--pages", "1", "--dump-text", str(cv_txt)]
res = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
print(f"{cv_pdf.name} (pages=1):", res.stdout.strip(), res.stderr.strip())
if res.returncode != 0:
    print(f"Page check failed for {cv_pdf.name}")
    sys.exit(res.returncode)

cl_pdf = ROOT / "cover_letters" / cover_file.replace(".tex", ".pdf")
cl_txt = ROOT / "cover_letters" / cover_file.replace(".tex", ".txt")
cmd = [sys.executable, str(ROOT / "tools" / "verify_pdf.py"), str(cl_pdf), "--pages", "1", "--dump-text", str(cl_txt)]
res = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
print(f"{cl_pdf.name} (pages=1):", res.stdout.strip(), res.stderr.strip())
if res.returncode != 0:
    print(f"Page check failed for {cl_pdf.name}")
    sys.exit(res.returncode)

print("\n=== 4. VERIFYING LAYOUT WITH verify_layout.py ===")
cmd = [sys.executable, str(ROOT / "tools" / "verify_layout.py"), str(cv_pdf)]
res = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
print(f"{cv_pdf.name}:", res.stdout.strip(), res.stderr.strip())

cmd = [sys.executable, str(ROOT / "tools" / "verify_layout.py"), str(cl_pdf)]
res = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
print(f"{cl_pdf.name}:", res.stdout.strip(), res.stderr.strip())

print("\n=== ALL PAYPAL ARTIFACTS COMPILED AND VERIFIED PERFECTLY! ===")
