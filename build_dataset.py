"""Convert a Natural Earth country boundary into H3 cells (CSV and Parquet).

Usage: python build_dataset.py [ISO3 code, default IND]
"""
import json
import sys
import urllib.request
from pathlib import Path

import h3
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

SOURCE = (
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
    "v5.1.2/geojson/ne_50m_admin_0_countries.geojson"
)
RESOLUTIONS = (3, 4)


def load_geometry(code):
    with urllib.request.urlopen(SOURCE) as response:
        features = json.load(response)["features"]
    for feature in features:
        if feature["properties"]["ADM0_A3"] == code:
            return feature["geometry"]
    raise ValueError(f"No country with code {code!r}")


def main(code="IND"):
    geometry = load_geometry(code)
    out = Path("data")
    out.mkdir(exist_ok=True)
    for res in RESOLUTIONS:
        # A cell is included if its center falls inside the boundary.
        cells = sorted(h3.geo_to_cells(geometry, res))
        name = out / f"{code}_res{res}"
        pacsv.write_csv(pa.table({"h3": cells}), f"{name}.csv")
        ids = pa.array([h3.str_to_int(c) for c in cells], type=pa.uint64())
        pq.write_table(pa.table({"h3": ids}), f"{name}.parquet")
        print(f"{code} resolution {res}: {len(cells)} cells")


if __name__ == "__main__":
    main(*sys.argv[1:2])
    
