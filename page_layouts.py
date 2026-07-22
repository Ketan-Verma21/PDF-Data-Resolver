"""
Each PDF "shape" (MIR_FIRST / GI_FIRST / GI_JC_ONLY) is its own class.

Every layout answers the same question -- "given a group starting on

page X with N customer rows, where does everything live?" -- via a

common interface, so the extractor doesn't need to know which shape

it's dealing with.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, Optional, Tuple


@dataclass
class GroupLayout:
    gi_page: int
    pages_for: Callable[[int], Tuple[Optional[int], int]]
    # ^ pages_for(position) -> (mir_page_or_None, jc_page)
    total_pages: int
    last_page_used: int


class PageLayout(ABC):
    """Base class for a PDF page-ordering strategy."""

    name = "BASE"

    @abstractmethod
    def compute(self, group_start_page: int, count: int) -> GroupLayout:
        ...


class MirFirstLayout(PageLayout):
    """MIR,JC, MIR,JC, ... , GI, blank"""

    name = "MIR_FIRST"

    def compute(self, group_start_page, count):
        total_pages = 2 * count + 2  # MIR/JC pairs + GI + blank
        gi_page = group_start_page + (2 * count)

        def pages_for(position):
            mir_page = group_start_page + (2 * position)
            return mir_page, mir_page + 1

        return GroupLayout(
            gi_page=gi_page,
            pages_for=pages_for,
            total_pages=total_pages,
            last_page_used=group_start_page + total_pages - 1,
        )


class GiFirstLayout(PageLayout):
    """GI, blank, JC,MIR, JC,MIR, ..."""

    name = "GI_FIRST"

    def compute(self, group_start_page, count):
        total_pages = 2 * count + 2  # GI + blank + JC/MIR pairs
        gi_page = group_start_page

        def pages_for(position):
            jc_page = group_start_page + 2 + (2 * position)
            mir_page = jc_page + 1
            return mir_page, jc_page

        return GroupLayout(
            gi_page=gi_page,
            pages_for=pages_for,
            total_pages=total_pages,
            last_page_used=group_start_page + total_pages - 1,
        )


class GiJcOnlyLayout(PageLayout):
    """GI, JC, JC, ... -- no MIR page, no blank page."""

    name = "GI_JC_ONLY"

    def compute(self, group_start_page, count):
        total_pages = count + 1  # GI + one JC page per row
        gi_page = group_start_page

        def pages_for(position):
            jc_page = group_start_page + 1 + position
            return None, jc_page  # no MIR page in this structure

        return GroupLayout(
            gi_page=gi_page,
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