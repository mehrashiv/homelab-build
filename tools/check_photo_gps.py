"""Report whether JPEG files contain EXIF GPS coordinates (run before committing photos).

Usage: python3 -I tools/check_photo_gps.py path/to/*.jpg
No dependencies. To strip metadata: exiftool -all= file.jpg  (or re-export the image).
"""
import struct
import sys


def gps_status(path):
    d = open(path, "rb").read()
    if d[:2] != b"\xff\xd8":
        return "not a JPEG"
    i = 2
    while i < len(d) - 4 and d[i] == 0xFF:
        marker = d[i + 1]
        length = struct.unpack(">H", d[i + 2:i + 4])[0]
        if marker == 0xE1 and d[i + 4:i + 10] == b"Exif\0\0":
            t = d[i + 10:i + 2 + length]
            e = "<" if t[:2] == b"II" else ">"
            off = struct.unpack(e + "I", t[4:8])[0]
            n = struct.unpack(e + "H", t[off:off + 2])[0]
            for k in range(n):
                entry = t[off + 2 + 12 * k:off + 14 + 12 * k]
                if struct.unpack(e + "H", entry[:2])[0] == 0x8825:
                    g = struct.unpack(e + "I", entry[8:12])[0]
                    gn = struct.unpack(e + "H", t[g:g + 2])[0]
                    tags = [struct.unpack(e + "H", t[g + 2 + 12 * j:g + 4 + 12 * j])[0] for j in range(gn)]
                    return "GPS LOCATION PRESENT" if 2 in tags else "ok (GPS block, no coordinates)"
            return "ok (EXIF, no GPS)"
        if marker == 0xDA:
            break
        i += 2 + length
    return "ok (no EXIF)"


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        s = gps_status(p)
        bad += s.startswith("GPS")
        print(f"{p}: {s}")
    sys.exit(1 if bad else 0)
