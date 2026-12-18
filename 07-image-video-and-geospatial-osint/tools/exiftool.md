# Tool Guide: ExifTool (Multimedia Deep Dive)

- **Official Documentation:** https://exiftool.org/ | **Cross-Reference:** Core installation covered in [Module 02 ExifTool Guide](../../02-privacy-and-operational-security/tools/exiftool.md)
- **License:** Perl Artistic License / GPL | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-01`, `LAB-07-03` (`osint-img-meta` provides pure-Python stdlib alternative)

## 1. Purpose & Key Forensic Flags
Reads and audits **EXIF (`IFD0`/`ExifIFD`/`GPSInfo`/`IFD1` thumbnail)**, **IPTC**, **XMP**, **ICC**, and **QuickTime/MP4 atoms** across >150 media formats.

```bash
# Command Type: Local processing (optional system tool; pure-Python alternative: osint-img-meta)
exiftool -G1 -a -s -n -struct image.jpg
# Extract stale embedded IFD1 thumbnail cleanly into thumbnail.jpg without touching original:
exiftool -b -ThumbnailImage image.jpg > thumbnail.jpg
```
- `-G1`: Shows specific metadata group (`ExifIFD`, `XMP-photoshop`, `IPTC`, `System`) so duplicate tag names don't collide!
- `-n`: Outputs signed Decimal Degrees (`-122.3321`) cleanly instead of DMS strings.

## 2. Limitations & Troubleshooting
- Writing tags via `-all=` leaves **JPEG pixel data untouched**, meaning `exiftool` strips metadata easily AND can equally forge camera/GPS strings (`07-03`).
- On `PDF`/`JPEG` files edited incrementally, `-ee` or XMP history inspection reveals leftover edit traces, whereas social CDN uploads strip everything cleanly.
