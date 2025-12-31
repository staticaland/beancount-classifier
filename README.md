# beancount-classifier

A Pythonic, fluent API for categorizing Beancount financial transactions.
Works with any Beancount importer (OFX, CSV, MT940, etc.).

## Installation

```bash
pip install beancount-classifier
```

## Quick Start

```python
from beancount_classifier import match, when, amount, TransactionClassifier

rules = [
    # Simple substring matching
    match("SPOTIFY") >> "Expenses:Music",
    match("NETFLIX") >> "Expenses:Entertainment",

    # Regex patterns
    match(r"REMA\s*1000").regex >> "Expenses:Groceries",

    # Case-insensitive matching
    match("starbucks").ignorecase >> "Expenses:Coffee",

    # Amount-based rules
    when(amount < 50) >> "Expenses:PettyCash",
    when(amount.between(100, 500)) >> "Expenses:Medium",

    # Combined conditions
    match("VINMONOPOLET").where(amount > 500) >> "Expenses:Alcohol:Fine",

    # Split across multiple accounts
    match("COSTCO") >> [
        ("Expenses:Groceries", 80),
        ("Expenses:Household", 20),
    ],

    # Shared expenses with roommates
    match("GROCERIES") >> "Expenses:Groceries" | shared("Assets:Receivables:Alex", 50),
]

classifier = TransactionClassifier(rules, default="Expenses:Uncategorized")
result = classifier.classify("SPOTIFY Premium", Decimal("-9.99"))
```

## Use with beangulp importers

```python
from beancount_classifier import match, amount, ClassifierMixin

class MyImporter(ClassifierMixin, beangulp.Importer):
    def __init__(self):
        self.transaction_patterns = [
            match("SPOTIFY") >> "Expenses:Music",
            when(amount < 50) >> "Expenses:PettyCash",
        ]
        self.default_account = "Expenses:Uncategorized"
```
