# deals-etl

![CI](https://github.com/akshayaediga7-code/deals-etl/actions/workflows/ci.yml/badge.svg)

A small Python ETL example: it cleans raw deal records and loads them into SQLite,
inserting new deals and updating the price of existing ones without creating duplicates.

## Run the tests

```
pip install -r requirements.txt
python -m pytest
```

GitHub Actions runs the tests automatically on every push and pull request.
