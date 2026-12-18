# Tasks — LAB-07-07

1. Run `.venv/bin/osint-raster ndvi lab-work/lab-07-07/sentinel_t1.json --svg lab-work/lab-07-07/t1_ndvi.svg`.
2. Run `.venv/bin/osint-raster compare lab-work/lab-07-07/sentinel_t1.json lab-work/lab-07-07/sentinel_t2.json`.
3. Inspect `significant_ndvi_drop_pixels` (`10` cells transitioning from dense canopy to cleared soil pad) while verifying `water_or_snow` reservoir cells remained steady!
4. Run `verify_lab.py`.
