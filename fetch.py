"""Fetch this year's daily weather for one station from NOAA GHCN and save it as Parquet.

Run:  uv run fetch.py
The data comes from the public bucket s3://noaa-ghcn-pds (no AWS account needed).
"""
# /// script
# requires-python = ">=3.12"
# dependencies = ["duckdb>=1.3", "pandas>=2.2", "tabulate>=0.9"]
# ///
import datetime
import duckdb

STATION = "USW00094728"  # New York, Central Park
YEAR = datetime.date.today().year

con = duckdb.connect()
con.sql("SET s3_region = 'us-east-1'")

# One row per day. Temperatures are in tenths of a degree Celsius, precipitation in tenths of a mm.
daily = con.sql(f"""
    PIVOT (
        SELECT strptime(DATE, '%Y%m%d')::DATE AS date, ELEMENT, DATA_VALUE / 10 AS value
        FROM read_parquet('s3://noaa-ghcn-pds/parquet/by_year/YEAR={YEAR}/ELEMENT=*/*.parquet',
                          hive_partitioning = true)
        WHERE ID = '{STATION}' AND ELEMENT IN ('TMAX', 'TMIN', 'PRCP') AND Q_FLAG IS NULL
    )
    ON ELEMENT USING first(value)
    ORDER BY date
""")

daily.write_parquet(f"data/central_park_{YEAR}.parquet")

# Show the last seven days in the README.
last_week = con.sql("SELECT strftime(date, '%Y-%m-%d') AS date, TMAX AS max_c, TMIN AS min_c, PRCP AS rain_mm FROM daily ORDER BY daily.date DESC LIMIT 7").df()
with open("README.md", encoding="utf-8") as f:
    readme = f.read().split("<!-- data -->")[0]
with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme + "<!-- data -->\n\n" + last_week.to_markdown(index=False) + "\n")

print(f"{len(daily.df())} days, last: {last_week['date'].iloc[0]}")
