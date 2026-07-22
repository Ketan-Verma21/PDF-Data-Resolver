from PyPDF2 import PdfReader, PdfWriter

reader = PdfReader(r"D:\LMC\Deccan\RA-11\Scanned\RA-11_merged.pdf")
writer = PdfWriter()

pages = list(reader.pages)

pages_to_remove = [9,10,19,20,29,30,39,40,49,50,59,60,65,66,75,76,87,88,93,94,101,102,113,114,119,120,133,134,139,140,149,150,159,160,165,166,175,176,181,182,187,188,193,194,199,200,213,214,227,228,233,234,243,244,255,256,285,286,299,300,305,306,311,312,333,334,359,360,365,366,375,376,381,382,387,388,393,394,407,408,435,436]

for page_num in sorted(pages_to_remove, reverse=True):
    pages.pop(page_num - 1)

for page in pages:
    writer.add_page(page)

with open(r"D:\LMC\Deccan\RA-11\Scanned\RA-11_merged_v1.pdf", "wb") as f:
    writer.write(f)

print("Pages removed successfully.")