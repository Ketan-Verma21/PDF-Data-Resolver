from PyPDF2 import PdfReader, PdfWriter

input_pdf = r"D:\LMC\Balaji Associates\RA-03\Scanned\RA-03_merged.pdf"
output_pdf = r"D:\LMC\Balaji Associates\RA-03\Scanned\RA-03_v1.pdf"

page1 = 14
page2 = 15

reader = PdfReader(input_pdf)
writer = PdfWriter()

# Convert to 0-based indices
i = page1 - 1
j = page2 - 1

pages = list(reader.pages)

# Swap the pages
pages[i], pages[j] = pages[j], pages[i]

# Write pages in new order
for page in pages:
    writer.add_page(page)

with open(output_pdf, "wb") as f:
    writer.write(f)

print(f"Swapped pages {page1} and {page2}")