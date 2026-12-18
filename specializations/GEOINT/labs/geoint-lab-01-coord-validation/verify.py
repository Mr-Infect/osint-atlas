import sys
from osint_atlas.specializations.workspaces import geoint_transform_and_ndvi
def main() -> int:
    res = geoint_transform_and_ndvi(lat1=51.5074, lon1=-0.1278, lat2=48.8566, lon2=2.3522, nir_band=0.7, red_band=0.1, green_band=0.2)
    assert 330.0 <= res["distance_km"] <= 355.0 and res["utm_zone"] == 30 and res["hemisphere"] == "N"
    print("GEOINT-LAB-01 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
