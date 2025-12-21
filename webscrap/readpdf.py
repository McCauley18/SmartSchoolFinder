from pypdf import PdfReader, PdfWriter

reader = PdfReader("../data/schools.pdf")

for i, page in enumerate(reader.pages):
    txt = page.extract_text()
    print(f"\n--- Page {i+1} ---\n")
    print(txt)