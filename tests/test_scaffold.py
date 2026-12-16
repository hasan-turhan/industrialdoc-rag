"""Check the repository's metadata header and router configuration format."""

import csv
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_metadata_header():
    with (ROOT / "data" / "metadata.csv").open(encoding="utf-8", newline="") as stream:
        assert next(csv.reader(stream)) == [
            "doc_id",
            "product_name",
            "manufacturer",
            "source_url",
            "filename",
            "sha256",
            "download_date",
            "language",
            "page_count",
            "file_size_bytes",
            "has_text_layer",
            "validation_status",
            "rejection_reason",
        ]


def test_router_rules_are_a_list():
    path = ROOT / "configs" / "section_router_rules.yaml"
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert isinstance(config["rules"], list)
