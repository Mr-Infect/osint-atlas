import sys
from osint_atlas.specializations.workspaces import geoint_transform_and_ndvi
def main() -> int:
    flood = geoint_transform_and_ndvi(lat1=12.1, lon1=15.0, lat2=12.1, lon2=15.0, nir_band=0.08, red_band=0.14, green_band=0.38)
    assert flood["ndwi"] > 0.6
    print("HRINT-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
