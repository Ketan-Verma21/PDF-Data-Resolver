"""
All the settings you actually need to touch live here. Nothing in the

other files should need editing between runs -- just this one.

"""

import os

import helper
import paths as path

class Config:

    def __init__(self):

        # -------------------------------
        # INPUT FILES
        # -------------------------------
        self.ra_excel_path = path.excel_akshika
        self.pdf_path = r"D:\LMC\Akshika DBG\4510018869\RA-01\Scanned\RA-01_v3.pdf"

        # -------------------------------
        # OUTPUT ROOT
        # -------------------------------
        self.output_root = r"D:\LMC\Akshika DBG\4510018869\RA-01\Separated"

        # -------------------------------
        # EXCEL COLUMNS
        # -------------------------------
        self.name_col = helper.alphabet_mapping['h']
        self.meter_col = helper.alphabet_mapping['l']
        # Column B holds a connection number that repeats for every row
        # belonging to the same connection -- this is what rows are
        # actually grouped by. (Name is still read separately, just for
        # folder naming -- two different connections can share a name.)
        self.group_col = helper.alphabet_mapping['b']

        # -------------------------------
        # ROW RANGE
        # -------------------------------
        self.start_row = 610 - 2
        self.end_row = 810 - 2  # Change if required

        # -------------------------------
        # PDF PAGE LAYOUT
        # -------------------------------
        # The scanned PDFs come in a few different page shapes. Set this to
        # match whichever PDF you're currently processing:
        #
        #   "MIR_FIRST"  : MIR,JC, MIR,JC, ... , GI, blank
        #                  (2 pages per row: MIR + JC. Ends with GI then blank.)
        #
        #   "GI_FIRST"   : GI, blank, JC,MIR, JC,MIR, ...
        #                  (same 2-pages-per-row shape, GI+blank moved to front.)
        #
        #   "GI_JC_ONLY" : GI, JC, JC, ...
        #                  (only 1 page per row -- no separate MIR page -- and
        #                  no blank page. One GI page starts the group,
        #                  followed by one JC page per customer row.)
        self.pdf_structure = "GI_FIRST"

        # -------------------------------
        # GI PAGE COUNT
        # -------------------------------
        # Normally the GI installation drawing is 1 page. Sometimes a
        # drawing is too big to fit on one page and spills onto a second
        # -- this varies by connection, not by PDF, so it can't be a
        # single on/off switch like pdf_structure.
        #
        # gi_pages_default applies to every connection unless overridden.
        # gi_pages_overrides lets you call out specific exceptions, keyed
        # by the connection number exactly as it appears in group_col
        # (column B).
        #
        # Example: connections "G012" and "G045" have a 2-page GI drawing,
        # everything else is the normal 1 page:
        #   self.gi_pages_overrides = {"G012": 2, "G045": 2}
        self.gi_pages_default = 1
        self.gi_pages_overrides = {}
        # -------------------------------
        # SAFETY SWITCH
        # -------------------------------
        # Leave this True the first time you run it. It prints every MIR/PNG/GI
        # page number it WOULD extract, for every customer, without writing any
        # files. Open the real PDF side by side and confirm the printed page
        # numbers actually match MIR/JC/GI/blank in the right places before you
        # set this to False and let it write real files.
        self.dry_run = False

    @property
    def dry_run_report_path(self):
        return os.path.join(self.output_root, "dry_run_page_mapping.xlsx")

    def gi_pages_for(self, group_id):
        return self.gi_pages_overrides.get(group_id, self.gi_pages_default)

    def ensure_output_root(self):
        os.makedirs(self.output_root, exist_ok=True)