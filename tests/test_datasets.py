"""Pruebas del registro DATASETS y de los CSV que trae el paquete."""

import re
from pathlib import Path

import pandas as pd
import pytest

from denguedata.datasets import DATASETS

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "denguedata" / "data"
REQUIRED_FIELDS = {
    "Filename",
    "Original name",
    "Source",
    "URL",
    "License",
    "Authors",
    "Changes",
    "Description",
}
OPEN_LICENSES = {"CC BY 4.0", "CC0: Public Domain"}


def test_datasets_is_dict():
    assert isinstance(DATASETS, dict)


def test_datasets_not_empty():
    assert len(DATASETS) > 0


def test_every_csv_is_registered():
    registered = {meta["Filename"] for meta in DATASETS.values()}
    assert registered == {path.name for path in DATA_DIR.glob("*.csv")}


@pytest.mark.parametrize("name", DATASETS)
def test_each_dataset_has_required_fields(name):
    meta = DATASETS[name]
    assert isinstance(name, str)
    assert isinstance(meta, dict)
    assert REQUIRED_FIELDS <= meta.keys()
    assert all(meta[field].strip() for field in REQUIRED_FIELDS)
    assert meta["License"] in OPEN_LICENSES
    assert meta["URL"].startswith("https://")


@pytest.mark.parametrize("name", DATASETS)
def test_csv_is_readable(name):
    path = DATA_DIR / DATASETS[name]["Filename"]
    df = pd.read_csv(path, encoding="utf-8", low_memory=False)
    assert len(df) > 0
    assert df.shape[1] > 1
    assert not any(str(column).startswith("Unnamed") for column in df.columns)


@pytest.mark.parametrize("filename", ["README.md", "datasets.md", "docs/index.md"])
def test_docs_list_every_dataset(filename):
    text = (ROOT / filename).read_text(encoding="utf-8")
    missing = [name for name in DATASETS if not re.search(rf"\b{name}\b", text)]
    assert missing == []
