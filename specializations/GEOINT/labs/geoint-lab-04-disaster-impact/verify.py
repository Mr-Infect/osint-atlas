import json, sys, tempfile
from pathlib import Path
from osint_atlas.geojson_validator import validate_geojson_file
def main() -> int:
    gj = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"id": "BASIN-1"}, "geometry": {"type": "Point", "coordinates": [2.3522, 48.8566]}}]}
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "impact.geojson"
        p.write_text(json.dumps(gj), encoding="utf-8")
        res = validate_geojson_file(p)
        assert res["valid"] is True and res["feature_count"] == 1
    print("GEOINT-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
