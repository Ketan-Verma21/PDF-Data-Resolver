"""
Ties everything together: walks customer groups from the RowResolver,

asks the PageLayout strategy where each group's pages live in the PDF,

and either writes real files or records a dry-run mapping row.
"""

import os

from PyPDF2 import PdfReader, PdfWriter

from text_utils import is_blank, safe_folder


class PdfGroupExtractor:

    def __init__(self, config, row_resolver, layout):
        self.config = config
        self.row_resolver = row_resolver
        self.layout = layout
        self.reader = PdfReader(config.pdf_path)
        self.dry_run_rows = []
        self._current_page = 0

    def run(self):
        self.config.ensure_output_root()

        for group_rows in self.row_resolver.iter_group_starts():
            stop = self._process_group(group_rows)
            if stop:
                break

        if self.config.dry_run:
            self._write_dry_run_report()
            print("\nDry run finished -- no PDF files were written.")
            print(f"Page mapping written to: {self.config.dry_run_report_path}")
            print(
                "Open it next to the real PDF and check the MIR/PNG/GI "
                "columns line up with the actual page content before "
                "setting dry_run = False."
            )
        else:
            print("\nCompleted Successfully.")

    def _process_group(self, group_rows):
        current_name = self.row_resolver.name_at(group_rows[0])
        group_id = self.row_resolver.group_id_at(group_rows[0])
        count = len(group_rows)

        gi_pages = self.config.gi_pages_for(group_id)
        group_layout = self.layout.compute(self._current_page, count, gi_pages=gi_pages)

        if group_layout.last_page_used >= len(self.reader.pages):
            print(
                f"STOPPED at row {group_rows[0]} ('{current_name}'): would "
                f"need page {group_layout.last_page_used + 1} but the PDF "
                f"only has {len(self.reader.pages)} pages. Everything "
                f"processed before this row should be correctly aligned -- "
                f"check the grouping starting here first."
            )
            return True  # signal caller to stop

        folder_paths = self._process_rows(current_name, count, group_rows, group_layout)

        if not self.config.dry_run:
            self._write_gi_pages(group_layout.gi_pages, folder_paths)

        self._current_page += group_layout.total_pages
        return False

    def _process_rows(self, current_name, count, group_rows, group_layout):
        folder_paths = []
        seen_meters = set()

        for position, excel_row in enumerate(group_rows):
            meter = self.row_resolver.meter_at(excel_row)
            if is_blank(meter) or meter in seen_meters:
                meter = f"UNKNOWN-row{excel_row}"
            seen_meters.add(meter)

            folder_name = f"{safe_folder(current_name)}_{meter}"
            customer_folder = os.path.join(self.config.output_root, folder_name)
            folder_paths.append(customer_folder)

            mir_page, jc_page = group_layout.pages_for(position)

            if self.config.dry_run:
                self.dry_run_rows.append({
                    "Source Row (df index)": excel_row,
                    "Customer": current_name,
                    "Meter": meter,
                    "Group Size": count,
                    "Structure": self.layout.name,
                    "Folder Name": folder_name,
                    "MIR Page": (mir_page + 1) if mir_page is not None else "N/A",
                    "PNG Page": jc_page + 1,
                    "GI Page(s)": self._format_gi_pages(group_layout.gi_pages),
                })
            else:
                self._write_customer_pages(customer_folder, mir_page, jc_page)

        return folder_paths

    def _write_customer_pages(self, customer_folder, mir_page, jc_page):
        os.makedirs(customer_folder, exist_ok=True)

        pages_to_write = [("PNG JC.pdf", jc_page)]
        if mir_page is not None:
            pages_to_write.insert(0, ("MIR.pdf", mir_page))

        for label, page in pages_to_write:
            self._write_single_page(page, os.path.join(customer_folder, label))

    def _write_gi_pages(self, gi_pages, folder_paths):
        for folder in folder_paths:
            out_path = os.path.join(folder, "GI.pdf")
            writer = PdfWriter()
            for page_index in gi_pages:
                writer.add_page(self.reader.pages[page_index])
            with open(out_path, "wb") as f:
                writer.write(f)

    @staticmethod
    def _format_gi_pages(gi_pages):
        one_indexed = [p + 1 for p in gi_pages]
        if len(one_indexed) == 1:
            return str(one_indexed[0])
        return f"{one_indexed[0]}-{one_indexed[-1]}"

    def _write_single_page(self, page_index, out_path):
        writer = PdfWriter()
        writer.add_page(self.reader.pages[page_index])
        with open(out_path, "wb") as f:
            writer.write(f)

    def _write_dry_run_report(self):
        import pandas as pd
        report_df = pd.DataFrame(self.dry_run_rows)
        report_df.to_excel(self.config.dry_run_report_path, index=False)