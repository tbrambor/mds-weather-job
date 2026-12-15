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
| 2026-12-11 |    10   |     5.6 |       0   |
| 2026-12-10 |    10   |     3.9 |       0   |
| 2026-12-09 |    10.6 |     3.3 |       0   |
| 2026-12-08 |     9.4 |     4.4 |       0   |
| 2026-12-07 |    19.4 |     5   |      16.5 |
| 2026-12-06 |    11.7 |     5   |       5.8 |
| 2026-12-05 |    18.9 |    10   |       8.9 |
