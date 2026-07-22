from pypdf import PdfReader, PdfWriter
input_pdf=r"D:\LMC\Balaji Associates\RA-05\Scanned\RA-05_merged.pdf"
output_pdf=r"D:\LMC\Balaji Associates\RA-05\Scanned\RA-05_rotated.pdf"
reader = PdfReader(input_pdf)
writer = PdfWriter()

for page in reader.pages:
    page.rotate(180)  # Rotate 90° clockwise
    writer.add_page(page)

with open(output_pdf, "wb") as output_file:
    writer.write(output_file)

print("PDF rotated successfully!")