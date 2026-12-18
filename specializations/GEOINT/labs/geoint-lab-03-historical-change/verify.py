import sys
from osint_atlas.specializations.workspaces import geoint_transform_and_ndvi
def main() -> int:
    pre = geoint_transform_and_ndvi(lat1=10, lon1=10, lat2=10, lon2=10, nir_band=0.72, red_band=0.12, green_band=0.18)
    post = geoint_transform_and_ndvi(lat1=10, lon1=10, lat2=10, lon2=10, nir_band=0.22, red_band=0.28, green_band=0.20)
    delta = post["ndvi"] - pre["ndvi"]
    assert delta < -0.5
    print("GEOINT-LAB-03 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
