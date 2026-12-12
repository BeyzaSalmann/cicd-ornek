# Örnek CI pipeline

Not ortalaması hesaplayan küçük bir Python uygulaması ve GitHub Actions iş akışı.
Aşamalar: statik analiz (flake8) → birim testleri (pytest, Python 3.11 ve 3.12) → Docker imajı oluşturma ve çalıştırma.

Yerelde: `pip install -r requirements-dev.txt && pytest`
