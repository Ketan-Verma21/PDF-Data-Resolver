from PyPDF2 import PdfReader, PdfWriter

input_pdf = r"D:\LMC\Balaji Associates\RA-02\Scanned\RA-02_merged.pdf"
output_pdf = r"D:\LMC\Balaji Associates\RA-02\Scanned\RA-02_v2.pdf"

page_after = 183          # Insert after this page number
num_blank_pages = 2      # Number of blank pages to insert

reader = PdfReader(input_pdf)
writer = PdfWriter()

for i, page in enumerate(reader.pages):
    writer.add_page(page)

    if i + 1 == page_after:
        for _ in range(num_blank_pages):
            writer.add_blank_page(
                width=page.mediabox.width,
                height=page.mediabox.height
            )

with open(output_pdf, "wb") as f:
    writer.write(f)

print(f"{num_blank_pages} blank page(s) inserted after page {page_after}.")