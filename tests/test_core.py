"""Pruebas de las tres funciones públicas de denguedata."""

import pandas as pd
import pytest

import denguedata as dd
from denguedata.datasets import DATASETS

UNKNOWN_NAME = "this_dataset_does_not_exist"


def test_list_datasets_returns_every_name_sorted():
    assert dd.list_datasets() == sorted(DATASETS)


@pytest.mark.parametrize("name", DATASETS)
def test_load_dataset_returns_dataframe(name):
    df = dd.load_dataset(name)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_load_dataset_rejects_unknown_name():
    with pytest.raises(ValueError, match=UNKNOWN_NAME):
        dd.load_dataset(UNKNOWN_NAME)


def test_load_dataset_reports_missing_file(monkeypatch):
    name = "philippines_dengue"
    broken_meta = {**DATASETS[name], "Filename": "missing.csv"}
    monkeypatch.setitem(DATASETS, name, broken_meta)
    with pytest.raises(FileNotFoundError):
        dd.load_dataset(name)


@pytest.mark.parametrize("name", DATASETS)
def test_dataset_info_returns_metadata(name):
    assert dd.dataset_info(name) == DATASETS[name]


def test_dataset_info_rejects_unknown_name():
    with pytest.raises(ValueError, match=UNKNOWN_NAME):
        dd.dataset_info(UNKNOWN_NAME)
