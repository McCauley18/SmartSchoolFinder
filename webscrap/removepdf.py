# pip install pypdf

from pypdf import PdfReader, PdfWriter

reader = PdfReader("../data/stage2.pdf")
writer = PdfWriter()

for page in reader.pages[:-2]:
    writer.add_page(page)

with open("../data/stage3.pdf", "wb") as f:
    writer.write(f)


