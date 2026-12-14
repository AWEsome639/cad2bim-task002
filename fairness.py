"""Compatibility shim: score002.py imports `fairness`, this repo ships `fairness002`.

Re-exports the public interface of fairness002 unchanged so the scorer
(which is shared verbatim across the eight-category CAD-to-IFC tasks)
needs no import edits. Do not add logic here; edit fairness002.py instead.
"""

from fairness002 import (
    CellIndex,
    Occupancy,
    aperture_record,
    normalize_aperture,
    parallel_support,
    railing_hits,
    supported_hits,
)

__all__ = [
    "CellIndex",
    "Occupancy",
    "aperture_record",
    "normalize_aperture",
    "parallel_support",
    "railing_hits",
    "supported_hits",
]
