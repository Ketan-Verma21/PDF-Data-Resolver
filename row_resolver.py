"""
Handles the Excel side: filling in merged-cell values and grouping

consecutive rows that belong to the same connection.
"""

from text_utils import is_blank


class RowResolver:
    """
    In sheets like this, cells (customer Name, connection number, etc.)

    are commonly merged across every row belonging to the same

    connection. When pandas reads a merged range, only the FIRST row

    gets the value -- every row below it comes back as NaN. Treating

    any blank cell as "not part of a group" silently drops real rows,

    undercounts the group, and throws off every page offset after it.

    Fix: a row counts as real data if it has a Meter value, even if a

    given cell is blank -- in that case that cell inherits the last

    seen value for its column. A row is only a genuine blank/separator

    row if it has no Meter value at all.

    Rows are grouped by the resolved value in `group_col` (the

    connection number), NOT by customer name -- two different

    connections can legitimately share a name, so name alone isn't a

    safe grouping key. Name is still resolved the same way, but only

    used for folder naming.
    """

    def __init__(self, dataframe, name_col, meter_col, group_col, start_row, end_row):
        self.df = dataframe
        self.name_col = name_col
        self.meter_col = meter_col
        self.group_col = group_col
        self.start_row = start_row
        self.end_row = end_row

        self._resolved_names = self._resolve_column(name_col)
        self._resolved_groups = self._resolve_column(group_col)

    def _resolve_column(self, col):
        """
        Fill down blank cells in `col` using the last seen value,

        for any row that has a Meter value (i.e. is real data). Rows

        with neither a value in `col` nor a Meter value resolve to None.
        """
        resolved = {}
        last_value = None

        for r in range(self.start_row, self.end_row):
            raw_value = str(self.df.iloc[r, col]).strip()
            raw_meter = str(self.df.iloc[r, self.meter_col]).strip()

            if not is_blank(raw_value):
                last_value = raw_value
                resolved[r] = raw_value
            elif not is_blank(raw_meter) and last_value is not None:
                resolved[r] = last_value  # merged-cell continuation row
            else:
                resolved[r] = None  # genuine blank/separator row

        return resolved

    def name_at(self, row_idx):
        return self._resolved_names[row_idx]

    def group_id_at(self, row_idx):
        return self._resolved_groups[row_idx]

    def meter_at(self, row_idx):
        return str(self.df.iloc[row_idx, self.meter_col]).strip()

    def find_group(self, start_idx):
        """
        Starting at start_idx, collect every consecutive row that

        resolves to the same connection number. Returns (group_rows, next_idx).
        """
        current_group_id = self.group_id_at(start_idx)
        group_rows = []
        idx = start_idx

        while idx < self.end_row and self.group_id_at(idx) == current_group_id:
            group_rows.append(idx)
            idx += 1

        return group_rows, idx

    def iter_group_starts(self):
        """
        Yields row indices to start a group at, skipping genuine

        blank/separator rows.
        """
        idx = self.start_row
        while idx < self.end_row:
            if self.group_id_at(idx) is None:
                idx += 1
                continue
            group_rows, next_idx = self.find_group(idx)
            yield group_rows
            idx = next_idx