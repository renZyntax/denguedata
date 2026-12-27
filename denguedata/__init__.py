"""denguedata: datasets abiertos de dengue, listos para usar con pandas."""

from .core import dataset_info, list_datasets, load_dataset
from .datasets import DATASETS

__version__ = "0.1.0"

__all__ = [
    "DATASETS",
    "__version__",
    "dataset_info",
    "list_datasets",
    "load_dataset",
]
