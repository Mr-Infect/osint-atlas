import sys
from osint_atlas.specializations.workspaces import geoint_transform_and_ndvi
def main() -> int:
    veg = geoint_transform_and_ndvi(lat1=0, lon1=0, lat2=0, lon2=0, nir_band=0.75, red_band=0.10, green_band=0.15)
    wat = geoint_transform_and_ndvi(lat1=0, lon1=0, lat2=0, lon2=0, nir_band=0.05, red_band=0.12, green_band=0.35)
    assert veg["ndvi"] > 0.6 and wat["ndwi"] > 0.5
    print("GEOINT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
