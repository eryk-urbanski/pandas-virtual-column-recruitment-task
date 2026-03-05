# pandas-virtual-column-recruitment-task

A small Python utility to add a computed column to a pandas DataFrame based on a simple arithmetic expression.

## Features

- Supports operators: `+`, `-`, `*`
- Operands can be column names or integer constants
- Evaluates expressions **left-to-right**
- Returns an empty DataFrame for invalid columns or operators

## Requirements

- Python 3.8+
- pandas
- pytest (for running tests)

You can install requirements via:

```bash
pip install pandas pytest