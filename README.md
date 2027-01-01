# h3datasets (prototype)

Example [H3](https://github.com/uber/h3) datasets, built as a prototype for
[uber/h3#841](https://github.com/uber/h3/issues/841).
This is a community project, not an official Uber repository.

## Contents

| Dataset | Resolution | Cells | Files |
|---|---|---|---|
| India | 3 | 251 | `data/IND_res3.csv`, `data/IND_res3.parquet` |
| India | 4 | 1,759 | `data/IND_res4.csv`, `data/IND_res4.parquet` |

Each file has one column, `h3`. CSV files store cell IDs as strings,
and Parquet files store them as `uint64`.

## Regenerate the data

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install h3 pyarrow
python build_dataset.py        # India
python build_dataset.py NPL    # another country, by Natural Earth ADM0_A3 code
```

## Source

Boundaries come from [Natural Earth](https://www.naturalearthdata.com/)
v5.1.2 (1:50m countries), which is in the public domain.

## Limitations

- A cell is included only if its center is inside the boundary, so parts of
  border and coastal areas are not covered, and small islands may be missed.
- Natural Earth's boundaries are not authoritative. In particular, its depiction
  of India differs from India's official map. Do not use this data for legal
  or official purposes.

## Feedback

Suggestions on format, resolutions and boundary sources are welcome on
[uber/h3#841](https://github.com/uber/h3/issues/841).

