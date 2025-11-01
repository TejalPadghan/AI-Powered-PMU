import pdfplumber

with pdfplumber.open("Tendernotice_1.pdf") as pdf:
    text = ""
    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

with open("rfp_extracted.txt", "w", encoding="utf-8") as out:
    out.write(text)
