"""Funciones para listar, describir y cargar los datasets."""

from pathlib import Path

import pandas as pd

from .datasets import DATASETS

_DATA_DIR = Path(__file__).parent / "data"


def list_datasets():
    """Devuelve los nombres de los datasets, en orden alfabético."""
    return sorted(DATASETS)


def dataset_info(name):
    """Devuelve los metadatos de un dataset: fuente, licencia, autores y cambios.

    Es una copia: modificarla no altera el registro. Lanza ValueError si el
    nombre no existe.
    """
    if name not in DATASETS:
        raise ValueError(
            f"Dataset '{name}' not found. "
            f"Available datasets: {', '.join(list_datasets())}"
        )
    return dict(DATASETS[name])


def load_dataset(name):
    """Carga un dataset y lo devuelve como un DataFrame de pandas.

    Lanza ValueError si el nombre no existe y FileNotFoundError si falta su CSV.
    """
    path = _DATA_DIR / dataset_info(name)["Filename"]
    if not path.exists():
        raise FileNotFoundError(f"Dataset file not found: {path.name}")
    # Con low_memory=False, pandas lee la columna entera antes de decidir su tipo.
    return pd.read_csv(path, low_memory=False)
