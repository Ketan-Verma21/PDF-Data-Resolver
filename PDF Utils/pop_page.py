from PyPDF2 import PdfReader, PdfWriter

reader = PdfReader(r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\RA-01_v2.pdf")
writer = PdfWriter()

pages = list(reader.pages)

pages_to_remove = [613,614]

for page_num in sorted(pages_to_remove, reverse=True):
    pages.pop(page_num - 1)

for page in pages:
    writer.add_page(page)

with open(r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\RA-01_v3.pdf", "wb") as f:
    writer.write(f)

print("Pages removed successfully.")