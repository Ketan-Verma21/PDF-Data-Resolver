"""
Each PDF "shape" (MIR_FIRST / GI_FIRST / GI_JC_ONLY) is its own class.

Every layout answers the same question -- "given a group starting on

page X with N customer rows, where does everything live?" -- via a

common interface, so the extractor doesn't need to know which shape

it's dealing with.

Every layout also accepts gi_pages: how many physical PDF pages the

GI installation drawing occupies for THIS group. Usually 1, but some

drawings are too large to fit on one page and spill onto a second.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple


@dataclass
class GroupLayout:
    gi_pages: List[int]
    # ^ every 0-indexed page the GI drawing occupies for this group,
    #   in reading order. Usually a single-item list.
    pages_for: Callable[[int], Tuple[Optional[int], int]]
    # ^ pages_for(position) -> (mir_page_or_None, jc_page)
    total_pages: int
    last_page_used: int


class PageLayout(ABC):
    """Base class for a PDF page-ordering strategy."""

    name = "BASE"

    @abstractmethod
    def compute(self, group_start_page: int, count: int, gi_pages: int = 1) -> GroupLayout:
        ...


class MirFirstLayout(PageLayout):
    """MIR,JC, MIR,JC, ... , GI(+GI...), blank"""

    name = "MIR_FIRST"

    def compute(self, group_start_page, count, gi_pages=1):
        total_pages = 2 * count + gi_pages + 1  # MIR/JC pairs + GI page(s) + blank
        gi_start = group_start_page + (2 * count)

        def pages_for(position):
            mir_page = group_start_page + (2 * position)
            return mir_page, mir_page + 1

        return GroupLayout(
            gi_pages=list(range(gi_start, gi_start + gi_pages)),
            pages_for=pages_for,
            total_pages=total_pages,
            last_page_used=group_start_page + total_pages - 1,
        )


class GiFirstLayout(PageLayout):
    """GI(+GI...), blank, JC,MIR, JC,MIR, ..."""

    name = "GI_FIRST"

    def compute(self, group_start_page, count, gi_pages=1):
        total_pages = 2 * count + gi_pages + 1  # GI page(s) + blank + JC/MIR pairs
        pairs_start = group_start_page + gi_pages + 1

        def pages_for(position):
            jc_page = pairs_start + (2 * position)
            mir_page = jc_page + 1
            return mir_page, jc_page

        return GroupLayout(
            gi_pages=list(range(group_start_page, group_start_page + gi_pages)),
            pages_for=pages_for,
            total_pages=total_pages,
            last_page_used=group_start_page + total_pages - 1,
        )


class GiJcOnlyLayout(PageLayout):
    """GI(+GI...), JC, JC, ... -- no MIR page, no blank page."""

    name = "GI_JC_ONLY"

    def compute(self, group_start_page, count, gi_pages=1):
        total_pages = count + gi_pages  # GI page(s) + one JC page per row
        jc_start = group_start_page + gi_pages

        def pages_for(position):
            jc_page = jc_start + position
            return None, jc_page  # no MIR page in this structure

        return GroupLayout(
            gi_pages=list(range(group_start_page, group_start_page + gi_pages)),
            pages_for=pages_for,
            total_pages=total_pages,
            last_page_used=group_start_page + total_pages - 1,
        )


_LAYOUTS = {
    cls.name: cls
    for cls in (MirFirstLayout, GiFirstLayout, GiJcOnlyLayout)
}


def get_layout(structure_name: str) -> PageLayout:
    try:
        return _LAYOUTS[structure_name]()
    except KeyError:
        valid = ", ".join(sorted(_LAYOUTS))
        raise ValueError(
            f"Unknown PDF_STRUCTURE '{structure_name}'. Use one of: {valid}."
        )