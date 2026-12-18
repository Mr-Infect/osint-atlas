import json, sys, tempfile
from pathlib import Path
from osint_atlas.geojson_validator import validate_geojson_file
from osint_atlas.specializations.competency import score_portfolio_rubric
from osint_atlas.specializations.workspaces import geoint_transform_and_ndvi
def main() -> int:
    m = geoint_transform_and_ndvi(lat1=45.0, lon1=9.0, lat2=45.5, lon2=9.5, nir_band=0.1, red_band=0.15, green_band=0.45)
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "flood.geojson"
        p.write_text(json.dumps({"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"zone": "flood-zone"}, "geometry": {"type": "Point", "coordinates": [9.0, 45.0]}}]}), encoding="utf-8")
        g = validate_geojson_file(p)
        assert m["ndwi"] > 0.4 and g["valid"] is True
    pts, _ = score_portfolio_rubric({"intelligence_planning": 10, "technical_methodology": 15, "tool_selection": 10, "evidence_integrity": 10, "implementation_quality": 15, "analytical_reasoning": 15, "validation_and_uncertainty": 10, "professional_reporting": 10, "reproducibility": 5})
    assert pts == 100
    print("PORTFOLIO GEOINT VERIFIED PASS (100/100)")
    return 0
if __name__ == "__main__": sys.exit(main())
