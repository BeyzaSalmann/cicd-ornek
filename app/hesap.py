"""Örnek uygulama: basit not ortalaması hesaplayıcı."""


def ortalama(notlar):
    """Not listesinin aritmetik ortalamasını döndürür."""
    if not notlar:
        raise ValueError("Not listesi boş olamaz")
    for n in notlar:
        if not 0 <= n <= 100:
            raise ValueError(f"Geçersiz not: {n}")
    return sum(notlar) / len(notlar)


def harf_notu(puan):
    """100'lük puanı harf notuna çevirir."""
    if not 0 <= puan <= 100:
        raise ValueError(f"Geçersiz puan: {puan}")
    sinirlar = [(90, "AA"), (85, "BA"), (80, "BB"), (75, "CB"),
                (70, "CC"), (65, "DC"), (60, "DD"), (50, "FD")]
    for alt, harf in sinirlar:
        if puan >= alt:
            return harf
    return "FF"
