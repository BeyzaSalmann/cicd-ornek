"""Uygulamayı komut satırından çalıştırır."""
import sys

from app.hesap import harf_notu, ortalama


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    notlar = [float(x) for x in argv] or [70, 85, 90]
    ort = ortalama(notlar)
    print(f"Ortalama: {ort:.2f} | Harf notu: {harf_notu(ort)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
