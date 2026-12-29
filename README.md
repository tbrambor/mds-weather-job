# mds-weather-job

A scheduled job for the last lecture of *Modern Data Structures* (Columbia QMSS, Fall 2026).

Every morning, GitHub Actions runs `fetch.py`. The script reads this year's daily weather for New York Central Park from NOAA's public [GHCN-Daily](https://registry.opendata.aws/noaa-ghcn/) Parquet files on S3 with DuckDB, writes `data/central_park_<year>.parquet`, and updates the table below. If the data changed, the job commits it.

- Schedule and steps: [`.github/workflows/fetch.yml`](.github/workflows/fetch.yml)
- Runs: the **Actions** tab
- Run it yourself: fork the repository, open **Actions**, enable workflows, then **Fetch weather data**, **Run workflow**.

Temperatures in °C, rain in mm. NOAA adds a day a few days to two weeks later, and the job picks it up on the next run.

## Central Park, last seven days

<!-- data -->

| date       |   max_c |   min_c |   rain_mm |
|:-----------|--------:|--------:|----------:|
| 2026-12-26 |     8.3 |     1.1 |       0   |
| 2026-12-25 |    12.8 |     1.7 |       5.8 |
| 2026-12-24 |    18.3 |    12.8 |      77   |
| 2026-12-23 |    16.7 |     6.1 |       0   |
| 2026-12-22 |     8.3 |     2.8 |       0   |
| 2026-12-21 |    11.1 |     5   |       0   |
| 2026-12-20 |     6.7 |    -1.1 |       0   |
