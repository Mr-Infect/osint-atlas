# Lesson 07-03: Image Metadata and EXIF Analysis

**Lesson ID:** `07-03` | **Estimated Duration:** 80 minutes | **Prerequisites:** `07-02`, Module 02 (`02-09`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Distinguish the three standard photographic metadata schemas: **EXIF** (`TIFF IFD0`/`ExifIFD`/`GPSInfo`), **IPTC** (`IIM`/`Core` editorial captions & credit), and **XMP** (`Adobe XML/RDF` edit history & software stack).
2. Inspect **embedded EXIF thumbnails (`IFD1`)** and **Orientation (`0x0112`)** flags to spot partial-edit mismatches where someone cropped the main canvas without regenerating the thumbnail!
3. Detect **internal metadata contradictions** (`ModifyDate` earlier than `DateTimeOriginal`, missing timezone `OffsetTimeOriginal`, conflicting software tags).
4. Explain why metadata presence or absence **never certifies image truth or capture location conclusively**.

---

## 1. Three Metadata Containers Inside Modern Images

| Standard | Technical Format & Marker | Typical Contents | Forensically Interesting Clues |
|---|---|---|---|
| **EXIF** | TIFF-structured binary IFDs inside JPEG `APP1` (`Exif\x00\x00`) or PNG `eXIf` | Camera make/model, focal length, ISO, shutter speed, `DateTimeOriginal`, `GPSLatitude/Longitude`, `Orientation` (`1..8`), `IFD1` Thumbnail | Camera clock errors, software rewrite traces, uncropped `IFD1` thumbnails! |
| **IPTC** | Binary IIM tags (`APP13`) or mirrored in XMP | News agency `By-line`, `Headline`, `CopyrightNotice`, `City/Country` | Editorial origin & licensing provenance on press wire photos |
| **XMP** | UTF-8 XML/RDF packet (`http://ns.adobe.com/xap/1.0/`) | `xmp:CreatorTool`, `photoshop:History`, `stEvt:action` (`saved`, `converted`, `cropped`), C2PA/rights refs | Explicit edit-software trace when editors forgot to strip XMP |

---

## 2. Subtle Forensic Contradictions Worth Checking
Even without private camera custody, internal fields frequently expose careless tampering or timezone confusion (`LAB-07-01`):
1. **Stale `IFD1` Thumbnail Mismatch**: Some editors modify or crop the main high-res JPEG canvas while forgetting to overwrite the embedded 160x120 EXIF thumbnail—exposing objects cropped out of the visible image!
2. **Orientation Flag (`0x0112`) Confusion**: Smartphones store pixels horizontally and rotate display via `Orientation = 6 (Rotate 90 CW)`. Software that strips EXIF without baking pixels in flips photos sideways—or shadow verification must verify top-left pixel layout (`rotate` baked or metadata!).
3. **Chronological Impossibility**: `ExifIFD:DateTimeOriginal = 2026:12:10 14:00:00` yet `XMP:CreateDate` or `GPSDateStamp` reads `2021-05-03`! (Check *clock drift* vs *deliberate backdating* before concluding malice—many cameras have unconfigured clocks resetting to `2000-01-01` after battery removal!)
4. **Software Signature Artifacts**: Claims `"Unedited straight out of smartphone camera"`, yet `Software: GIMP 2.10` or `Adobe Photoshop` sits alongside quantized `DQT` tables differing from the camera vendor's native tables!

---

## 3. Why EXIF Never Proves Authenticity Alone
- **Social Stripping**: Major social networks delete almost all EXIF/GPS tags on upload for user privacy—so zero EXIF is the *normal state* of web imagery!
- **Trivial Forgery**: Anyone can clone valid iPhone EXIF headers and spoof GPS coordinates onto a synthetic diagram in one `exiftool` command (`-TagsFromFile real.jpg`).

```bash
# Command Type: Local processing (uses OSINT-ATLAS stdlib osint-img-meta CLI; LAB-07-01)
.venv/bin/python -c '
# Demonstrate PNG/JPEG metadata inspection concept using ImageMagick or osint-img-meta
print("Use: .venv/bin/osint-img-meta <image_file> --json")
'
```

---

## 4. Knowledge Check
1. **A photo's main canvas shows only a neutral warehouse wall, while `IFD1` thumbnail bytes still show a parked branded truck along the left edge. What happened?**
   - *Answer*: An editor cropped out the truck in the main pixel stream without updating or stripping the embedded EXIF thumbnail (`IFD1`), revealing crop manipulation.
2. **An uploaded social photograph has zero camera make/model or GPS EXIF fields. Does this suggest tampering?**
   - *Answer*: No—social media platforms routinely strip EXIF/GPS blocks automatically during upload ingestion.

---

## 5. Key Takeaways & References
- Cross-check `EXIF` timestamps, `GPSDateStamp` (UTC!), `XMP` creator tools, and `IFD1` thumbnails for internal consistency.
- Remember camera clocks drift innocently and `ExifTool` writes arbitrary fake tags cleanly—always seek external corroboration.

**References:**
- `M07-REF-02`: ExifTool Tag Documentation (https://exiftool.org/)

**Next Recommended Lesson:** [07-04: Image Hashing and Perceptual Similarity](07-04-image-hashing-and-perceptual-similarity.md)
