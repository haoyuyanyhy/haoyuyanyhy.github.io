"""Build the website's CV from the application CV, with the phone number removed.

Usage (from the site folder):
    python tools/make_web_cv.py [path/to/HaoyuYan_CV.docx]

Rule: the public CV never contains a phone number. The original .docx is never
modified; a temporary copy is edited and exported to assets/HaoyuYan_CV.pdf
through Microsoft Word, then the PDF text is checked for any phone number.
"""
import re
import sys
import tempfile
import zipfile
from pathlib import Path

import fitz  # PyMuPDF
import win32com.client

DEFAULT_SRC = Path(r"D:\Academic\Extracurricular\Grad_application\Applications\CV\HaoyuYan_CV_v4\HaoyuYan_CV.docx")
site = Path(__file__).resolve().parent.parent
dst_pdf = site / "assets" / "HaoyuYan_CV.pdf"

# A phone number such as "(717) 364-7281", "717-364-7281" or "+1 717 364 7281",
# together with the separator (" · ", " | ", ", ") that precedes it.
PHONE = r"(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}"
PHONE_WITH_SEP = re.compile(r"\s*(?:\u00b7|\||,|•)\s*" + PHONE + r"|" + PHONE + r"\s*(?:\u00b7|\||•)\s*")

src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SRC

with tempfile.TemporaryDirectory() as tmp:
    web_docx = Path(tmp) / "cv_web.docx"
    removed = 0
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(web_docx, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("word/") and item.filename.endswith(".xml"):
                xml = data.decode("utf8")

                def scrub(m):
                    global removed
                    body, n = PHONE_WITH_SEP.subn("", m.group(2))
                    removed += n
                    return m.group(1) + body + m.group(3)

                # only touch visible text runs (<w:t>…</w:t>), never layout attributes
                xml = re.sub(r"(<w:t(?:\s[^>]*)?>)([^<]*)(</w:t>)", scrub, xml)
                data = xml.encode("utf8")
            zout.writestr(item, data)

    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(str(web_docx), False, True)
        pages = doc.ComputeStatistics(2)
        doc.ExportAsFixedFormat(str(dst_pdf), 17)  # 17 = PDF
        doc.Close(False)
    finally:
        word.Quit()

pdf = fitz.open(dst_pdf)
text = "".join(page.get_text() for page in pdf)
pdf.close()
if re.search(PHONE, text):
    dst_pdf.unlink()
    sys.exit("A phone number is still in the exported PDF, so it was deleted. Check the CV header.")

print(f"removed {removed} phone number(s); wrote {dst_pdf.relative_to(site)} ({pages} pages), no phone number in text")
