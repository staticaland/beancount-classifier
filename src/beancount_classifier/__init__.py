"""Beancount Classifier - Transaction classification for humans.

A Pythonic, fluent API for categorizing financial transactions.
Works with any Beancount importer (OFX, CSV, MT940, etc.).

Example:
    from beancount_classifier import match, when, amount, TransactionClassifier

    rules = [
        match("SPOTIFY") >> "Expenses:Music",
        match(r"REMA\\s*1000").regex >> "Expenses:Groceries",
        when(amount < 50) >> "Expenses:PettyCash",
    ]

    classifier = TransactionClassifier(rules, default="Expenses:Uncategorized")
"""

from beancount_classifier.classify import (
    # Core classes
    TransactionPattern,
    TransactionClassifier,
    ClassificationResult,
    AccountSplit,
    SharedExpense,
    AmountCondition,
    AmountOperator,
    # Fluent API
    amount,
    match,
    when,
    field,
    shared,
    counterparty,
    # Mixin for importers
    ClassifierMixin,
)
from beancount_classifier.import_fingerprints import (
    IMPORT_FINGERPRINT_META_KEY,
    ImportFingerprintTracker,
    entry_import_fingerprint,
    fingerprint,
)

__all__ = [
    # Core classes
    "TransactionPattern",
    "TransactionClassifier",
    "ClassificationResult",
    "AccountSplit",
    "SharedExpense",
    "AmountCondition",
    "AmountOperator",
    # Fluent API
    "amount",
    "match",
    "when",
    "field",
    "shared",
    "counterparty",
    # Mixin for importers
    "ClassifierMixin",
    # Import fingerprint helpers
    "IMPORT_FINGERPRINT_META_KEY",
    "ImportFingerprintTracker",
    "entry_import_fingerprint",
    "fingerprint",
]
