import datetime

from beancount.core import data
from beancount_classifier import (
    IMPORT_FINGERPRINT_META_KEY,
    ImportFingerprintTracker,
    entry_import_fingerprint,
    fingerprint,
)


def test_fingerprint_hashes_delimited_parts() -> None:
    assert fingerprint(["2025-10-24", "ESPRESSO HOUSE", "", "49.00", 0]) == (
        "d0133a3a19785631b99dbbc5"
    )


def test_tracker_adds_stable_occurrences_for_identical_parts() -> None:
    tracker = ImportFingerprintTracker()
    parts = ["2025-10-24", "-49.00", "ESPRESSO HOUSE"]

    first = tracker.fingerprint(parts)
    second = tracker.fingerprint(parts)
    tracker.reset()

    assert first != second
    assert tracker.fingerprint(parts) == first


def test_entry_import_fingerprint_reads_transaction_metadata() -> None:
    txn = data.Transaction(
        meta={IMPORT_FINGERPRINT_META_KEY: "abc123"},
        date=datetime.date(2025, 10, 24),
        flag="*",
        payee=None,
        narration="TEST",
        tags=data.EMPTY_SET,
        links=data.EMPTY_SET,
        postings=[],
    )

    assert entry_import_fingerprint(txn) == "abc123"
    assert (
        entry_import_fingerprint(data.Open({}, txn.date, "Assets:Bank", None, None))
        is None
    )
