import pytest

from app.hesap import harf_notu, ortalama
from app.main import main


def test_ortalama():
    assert ortalama([60, 80, 100]) == 80


def test_bos_liste_hata_verir():
    with pytest.raises(ValueError):
        ortalama([])


def test_gecersiz_not_hata_verir():
    with pytest.raises(ValueError):
        ortalama([50, 120])


@pytest.mark.parametrize("puan,beklenen", [
    (95, "AA"), (85, "BA"), (72, "CC"), (60, "DD"), (49, "FF"),
])
def test_harf_notu(puan, beklenen):
    assert harf_notu(puan) == beklenen


def test_main(capsys):
    assert main(["70", "80"]) == 0
    assert "Ortalama: 75.00" in capsys.readouterr().out
