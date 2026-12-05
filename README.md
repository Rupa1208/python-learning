# Python Learning

Learning Python and Appian AI as part of a 12-week plan.
Final project: **AI Invoice-to-Case Assistant** (Python + LLM + Appian).

Started: 19 Nov 2026

## Progress

**Week 1 - Basics**
- Python setup, variables, `if/elif/else`, functions, loops, lists, dictionaries
- Git and GitHub: first commit and push

**Week 2 - Files, JSON, error handling**
- Reading and writing files, JSON, `try/except`
- Appian AI Skills: document classification and extraction, reconciliation

**Week 3 - APIs and Appian AI**
- Virtual environments, `pip`, `requests`
- Calling a public API, saving and filtering the JSON response
- Grouping data: totals per vendor
- Appian email classification, model retraining and comparison

## Scripts
| File | What it does |
|---|---|
| `check_amount.py` | Classifies invoice amounts as Normal / High / Very high |
| `invoice_dict.py` | Invoices as dictionaries |
| `json_summary.py` | Reads invoices from JSON and prints a summary |
| `safe_reader.py` | Reads JSON safely with error handling |
| `first_api.py` | First API call with `requests` |
| `save_users.py` | Fetches users from an API and saves a cleaned file |
| `filter_users.py` | Filters saved users by email domain |
| `vendor_totals.py` | Totals and counts invoices per vendor |

## How to run