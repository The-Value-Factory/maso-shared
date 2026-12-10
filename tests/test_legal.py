import json
from pathlib import Path

from maso_shared.legal.catalog import load_catalog


def test_shared_catalog_contains_maso_order_legal_versions() -> None:
    root = Path(__file__).parents[1] / "src" / "maso_shared" / "legal"
    catalog = load_catalog(root)

    assert catalog.document("maso.terms_and_conditions").version == "1.1"
    assert catalog.document("maso.privacy_policy").version == "3.4"
    assert catalog.document("maso.terms_and_conditions").effective_date == "2026-12-09"
    assert catalog.document("maso.privacy_policy").effective_date == "2026-11-26"


def test_shared_sources_are_present() -> None:
    root = Path(__file__).parents[1] / "src" / "maso_shared" / "legal"
    catalog = load_catalog(root)

    for document in catalog.documents:
        assert catalog.source_path(document.source).is_file(), document.id


def test_maso_terms_keep_versioned_reacceptance_copy_in_every_locale() -> None:
    root = Path(__file__).parents[1] / "src" / "maso_shared" / "legal" / "maso" / "website"
    locale_files = sorted(root.glob("*.json"))

    assert {path.stem for path in locale_files} == {"da", "de", "en", "es", "fr", "it", "nl", "pl", "pt", "sv"}
    for path in locale_files:
        terms = json.loads(path.read_text(encoding="utf-8"))["terms"]
        assert len(terms["acceptance"]["items"]) == 4, path
        assert len(terms["articles"][12]["blocks"]) >= 3, path
