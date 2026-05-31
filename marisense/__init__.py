"""MARISENSE: Maritime Systems Intelligence Framework.

Independent Subsystem Modeling with AI-Assisted Aggregation.
Maritime System Health Index (MSHI) composite metric for maritime governance.
"""

__version__ = "1.0.0"
__author__ = "Samir Baladi"
__email__ = "gitdeeper@gmail.com"
__license__ = "MIT"
__doi__ = "10.5281/zenodo.20475603"

from marisense.pipeline import MarisenseAssessor
from marisense.mshi import MaritimeHealthIndex

__all__ = ["MarisenseAssessor", "MaritimeHealthIndex"]
