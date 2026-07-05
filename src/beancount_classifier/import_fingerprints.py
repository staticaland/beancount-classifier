"""Helpers for deterministic importer transaction fingerprints."""

from __future__ import annotations

import hashlib
from collections import Counter
from collections.abc import Iterable

from beancount.core import data

IMPORT_FINGERPRINT_META_KEY = "import_fingerprint"


def fingerprint(parts: Iterable[object], length: int = 24) -> str:
    """Return a short stable digest for delimiter-separated identity parts."""
    payload = "\0".join(str(part) for part in parts)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:length]


class ImportFingerprintTracker:
    """Per-file occurrence counter for duplicate raw transaction rows."""

    def __init__(self) -> None:
        self._occurrences: Counter[tuple[str, ...]] = Counter()

    def reset(self) -> None:
        self._occurrences.clear()

    def fingerprint(self, parts: Iterable[object], length: int = 24) -> str:
        key = tuple(str(part) for part in parts)
        occurrence = self._occurrences[key]
        self._occurrences[key] += 1
        return fingerprint((*key, occurrence), length=length)


def entry_import_fingerprint(
    entry: data.Directive,
    meta_key: str = IMPORT_FINGERPRINT_META_KEY,
) -> str | None:
    """Read an import fingerprint from Beancount transaction metadata."""
    if not isinstance(entry, data.Transaction):
        return None
    value = entry.meta.get(meta_key)
    return str(value) if value else None
