import sys
from osint_atlas.specializations.workspaces import dfir_inspect_magic_bytes
def main() -> int:
    assert "PDF" in dfir_inspect_magic_bytes("255044462d312e37")["detected_format"]
    assert "SQLite" in dfir_inspect_magic_bytes("53514c69746520666f726d6174")["detected_format"]
    print("DFIR-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
