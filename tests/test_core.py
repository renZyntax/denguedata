"""Pruebas de las tres funciones públicas, que viven en denguedata/core.py."""

from pathlib import Path

import pandas as pd
import pytest

import denguedata
from denguedata.core import dataset_info, list_datasets, load_dataset
from denguedata.datasets import DATASETS

UNKNOWN_NAME = "this_dataset_does_not_exist"


def test_package_exports_core_functions():
    assert denguedata.list_datasets is list_datasets
    assert denguedata.dataset_info is dataset_info
    assert denguedata.load_dataset is load_dataset


def test_list_datasets_returns_list():
    assert isinstance(list_datasets(), list)


def test_list_datasets_returns_every_name_sorted():
    assert list_datasets() == sorted(DATASETS)


@pytest.mark.parametrize("name", DATASETS)
def test_load_dataset_returns_dataframe(name):
    df = load_dataset(name)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_load_dataset_invalid_name():
    with pytest.raises(ValueError, match=UNKNOWN_NAME):
        load_dataset(UNKNOWN_NAME)


def test_load_dataset_file_not_found(monkeypatch):
    name = list_datasets()[0]
    monkeypatch.setattr(Path, "exists", lambda self: False)
    with pytest.raises(FileNotFoundError, match="Dataset file not found"):
        load_dataset(name)


def test_load_dataset_names_the_missing_file(monkeypatch):
    name = list_datasets()[0]
    monkeypatch.setitem(DATASETS, name, {**DATASETS[name], "Filename": "missing.csv"})
    with pytest.raises(FileNotFoundError, match="Dataset file not found: missing.csv"):
        load_dataset(name)


@pytest.mark.parametrize("name", DATASETS)
def test_dataset_info_returns_metadata(name):
    info = dataset_info(name)
    assert isinstance(info, dict)
    assert info == DATASETS[name]


def test_dataset_info_returns_a_copy():
    name = list_datasets()[0]
    dataset_info(name)["License"] = "changed"
    assert DATASETS[name]["License"] != "changed"


def test_dataset_info_invalid_name():
    with pytest.raises(ValueError, match=UNKNOWN_NAME):
        dataset_info(UNKNOWN_NAME)
