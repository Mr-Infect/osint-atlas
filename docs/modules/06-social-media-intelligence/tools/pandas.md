# Tool Guide: Pandas (SOCMINT Time-Series & Aggregation Mode)

- **Official Documentation:** https://pandas.pydata.org/docs/ | **Cross-Reference:** Installation & CSV cleaning covered in [Module 04 Pandas Guide](../../04-data-collection-and-processing/tools/pandas.md)
- **License:** BSD 3-Clause | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-06`, `06-07`), `LAB-06-02`, `LAB-06-03`

## 1. Purpose in SOCMINT
In Module 06, Pandas shines at **UTC `DatetimeIndex` resampling (`df.resample('15min').count()`)**, **rolling mean/standard-deviation z-score burst detection**, **per-account inter-arrival `.diff()` calculation**, and **crosstab co-hashtag aggregation** across 10k–100k posts.

## 2. Key Pitfalls (`Local processing`)
```python
# Standard Pandas UTC time-series resampling pattern (mirrors osint-temporal CLI):
# df["ts"] = pd.to_datetime(df["created_utc"], utc=True)
# hourly = df.set_index("ts").resample("1h")["post_id"].count()
# z = (hourly - hourly.mean()) / hourly.std(ddof=0)
```
- **Missing Zero Bins Trap**: Grouping purely on observed post timestamps omits quiet hours with `0` posts—distorting mean $\mu$ and $\sigma$! Resampling with `.resample("1h")` preserves empty `0`-count bins cleanly.
- **RAM Budget on 100k+ Rows**: On 4 GB machines, filter unneeded text columns when running pure timestamp/edge aggregations (`usecols=[...]`).
