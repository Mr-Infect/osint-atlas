# Tool Guide: Plotly

- **Official Documentation:** https://plotly.com/python/
- **License:** MIT License (`plotly.py`) | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-06`, `06-07`)

## 1. Purpose & Architecture
Plotly renders interactive hoverable HTML charts (`fig.write_html("timeline.html", include_plotlyjs=True)`) so investigators can inspect exact UTC timestamps, account handles, and outlier posts dynamically while reviewing a burst spike locally in Firefox.

## 2. OPSEC & Offline Bundling Watchouts
- **External CDN Leak Default**: Beware `include_plotlyjs='cdn'`—opening a standalone HTML report fetches `cdn.plot.ly` over the internet! Set `include_plotlyjs=True` for completely air-gapped HTML artifacts.
- **When NOT to use**: For static Markdown reports or `> 50,000` unaggregated scatter points inside a 4 GB browser tab, downsample or export static Matplotlib/`osint-temporal` SVG charts instead.
