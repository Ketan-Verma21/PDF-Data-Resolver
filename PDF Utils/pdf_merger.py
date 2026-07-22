from PyPDF2 import PdfMerger

merger = PdfMerger()

pdfs = [
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_115017.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_115847.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_120139.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_120305.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_120643.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_120918.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_121148.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_170517.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_171348.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_171613.pdf",
    r"D:\LMC\Balaji Associates\RA-05\Scanned\Ra -05_260721_171816.pdf"
]

for pdf in pdfs:
    merger.append(pdf)

output_file = r"D:\LMC\Balaji Associates\RA-05\Scanned\RA-05_merged.pdf"
merger.write(output_file)
merger.close()

print("PDFs merged successfully!")