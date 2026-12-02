# AI Data Analyst

Ask a table for the max, the min, or the average of a numeric column.

People look this up as `ai data analysis github` when they want source code they can run, read, and change.

## Features

- The first row is the header.
- max, min, and average are supported.
- The column must be numeric.
- Unknown columns are rejected.

## Quick start

```bash
python ai_data_analyst.py
python test_ai_data_analyst.py
```

## Example

```python
from ai_data_analyst import Table
print(Table(["amount"], [["2"], ["4"]]).ask("average amount"))
```

## How it fits together

load rows, then ask(). The number is computed from the rows, so you can audit it.

## Limits

Questions use the words max, min, or average plus the column name.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
