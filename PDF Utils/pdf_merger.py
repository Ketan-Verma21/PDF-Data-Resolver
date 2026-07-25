from PyPDF2 import PdfMerger

merger = PdfMerger()

pdfs = [
  r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\RA-1, Po no-869_260709_123739.pdf",
r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\Ra-1, po no-869_260709_125133.pdf",
r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\Ra-1, po no-869_260709_125442.pdf",
r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\Ra-1, po no-869_260709_125626.pdf"
]

for pdf in pdfs:
    merger.append(pdf)

output_file = r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\RA-01_merged.pdf"
merger.write(output_file)
merger.close()

print("PDFs merged successfully!")