# Courier delivery and water quality analysis

Python exercises for summarizing delivery times and classifying sample water readings using explicit thresholds.

[question1.py](question1.py) counts pending packages separately so they do not lower the average delivery time. It lists deliveries taking more than five days and sorts completed deliveries by time.

[question2.py](question2.py) labels a sample “Safe” when pH is between 6.5 and 8.5 inclusive, turbidity is at most 5 and dissolved oxygen is at least 5. This is a classroom classification rule. It cannot establish whether water is safe to drink.

Edit `packages` or `locations` in the corresponding file to try different data.

## Run locally

Use Python 3.11 or later from the repository root. The scripts use the standard library.

```sh
python -X utf8 question1.py
python -X utf8 question2.py
```

## Sample output

```text
Delivered packages: 3
Pending packages: 2
Fastest delivery: PKG101 to Delhi (3 days)
Average delivery time: 5.00 days

Highest dissolved oxygen: North Park (8.5)
Average pH: 6.78
```

## Python launcher

Run commands in the extracted project folder. The examples use `python` for Python 3.11 or later. If needed, substitute `python3` on Linux or macOS, or `py -3` on Windows. Use `-X utf8` when redirecting Unicode output to a file.
