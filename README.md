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
| 2026-12-02 |     9.4 |     2.8 |       0   |
| 2026-12-01 |     9.4 |     5   |       0   |
| 2026-11-30 |    14.4 |     6.7 |      10.7 |
| 2026-11-29 |    14.4 |     6.1 |       0   |
| 2026-11-28 |    10.6 |     6.1 |       0   |
| 2026-11-27 |    13.9 |     7.2 |       6.6 |
| 2026-11-26 |    11.1 |     5.6 |      55.4 |
