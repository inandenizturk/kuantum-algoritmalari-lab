# Kuantum Algoritmaları Laboratuvarı

Qiskit ile simüle edilmiş altı kuantum deneyi ve bunları tarayıcıda gösteren bir web arayüzü.
TURK.Ai stajı kapsamında hazırlanmıştır (Aralık 2026).

Her modül, kuantum hesaplamanın bir temel fikrini gösteriyor ve sonucu teorik değerle karşılaştırıyor.

## Modüller ve sonuçlar

| Modül | Dosya | Ne gösteriyor? | Teori | Ölçüm (1000 atış) |
|---|---|---|---|---|
| Bell çifti | `bell_func.py` | İki qubitin dolanık olması | sadece 00 ve 11 | 00 ≈ 500, 11 ≈ 500, 01 = 10 = 0 |
| CHSH testi | `chsh_func.py` | Dolanıklığın klasik fizikle açıklanamaması | S = 2√2 ≈ 2.828 (klasik sınır 2) | S ≈ 2.83 |
| Kuantum ışınlanma | `isinlanma_func.py` | Bir qubitin gönderilmeden aktarılması | Bob'un qubiti hep 1 | 1000 / 1000 |
| Grover arama | `grover8_func.py` | 8 kutuda arama, √N hızlanma | 2 turda %94.5 | ~%94 |
| Faz kestirimi | `faz_kestirimi_func.py` | Bir kapının gizli açısını ölçmek (ters QFT) | ¼ tur → 01 | 1000 / 1000 |
| Shor algoritması | `shor_func.py` | 15'i çarpanlarına ayırmak | 15 = 3 × 5 | ölçümlerin yarısı 3 × 5 veriyor |

## Grafikler

**CHSH testi:** açıya göre S. Kırmızı çizginin (S = 2) üstü klasik fizikle açıklanamaz.

![CHSH grafiği](chsh_grafik.png)

**Grover:** tur sayısına göre hazineyi bulma olasılığı. En iyi sonuç 2. turda; fazla tur başarıyı düşürüyor.

![Grover grafiği](grover_grafik.png)

## Kurulum ve çalıştırma

```bash
pip install -r requirements.txt
```

**Web arayüzü:**
```bash
python web.py
```
Tarayıcıda: http://localhost:8000

**Testler:**
```bash
python -m unittest test_kuantum
```

**Tek bir modül:** her dosya tek başına da çalışır, örneğin `python bell_func.py` devre şemasını ve sonucu yazdırır.

**Grafikleri yeniden çizmek:** `python chsh_func.py` ve `python grover_grafik.py`

## Klasör yapısı

```
kuantum-algoritmalari-lab/
├── bell_func.py            Bell çifti
├── chsh_func.py            CHSH testi + grafik
├── isinlanma_func.py       Kuantum ışınlanma
├── grover8_func.py         Grover (N = 8)
├── grover_grafik.py        Grover tur–başarı grafiği
├── faz_kestirimi_func.py   Faz kestirimi (2 qubit, ters QFT)
├── shor_func.py            Shor (N = 15, a = 7)
├── web.py                  FastAPI web arayüzü
├── test_kuantum.py         Otomatik testler
├── requirements.txt        Gerekli paketler
├── chsh_grafik.png
├── grover_grafik.png
└── ogrenme_adimlari/       Öğrenme sürecindeki ara adımlar (düz kod halleri)
```

Her modül aynı kalıbı izliyor: devreyi kuran ve `(sayim, devre)` döndüren bir fonksiyon, altında da dosya tek başına çalıştırıldığında sonucu yazdıran bir `if __name__ == "__main__":` bloğu. Web arayüzü bu fonksiyonları çağırıp sonuçları gösteriyor.

## Kısa teori

**Bell çifti.** H kapısı bir qubiti süperpozisyona sokar, CNOT onu ikinci qubite bağlar. Sonuç: (|00⟩ + |11⟩)/√2. İki qubit ayrı ayrı rastgele ama hep aynı.

**CHSH testi.** Alice ve Bob dolanık çifti farklı açılarda ölçer. Dört korelasyonun birleşimi S, klasik dünyada en fazla 2 olabilir (Bell teoremi). Kuantum mekaniği 2√2'ye izin verir. Ölçülen S > 2, dolanıklığın gerçek olduğunu gösterir.

**Kuantum ışınlanma.** Alice'in mektup qubiti, önceden paylaşılmış bir dolanık çift ve 2 klasik bit kullanılarak Bob'a aktarılır. Bob'un düzeltmeleri (X ve Z) ertelenmiş ölçüm ilkesiyle CNOT ve CZ kapılarıyla uygulandı. Bilgi ışıktan hızlı gitmez, çünkü Bob, Alice'in 2 biti olmadan qubitini düzeltemez.

**Grover arama.** Kâhin (CCZ) hazinenin işaretini eksi yapar, difüzör (H X CCZ X H) her genliği ortalamaya göre aynalar. Her tur hazineye doğru sabit bir açı döndürür: başarı olasılığı sin²((2k+1)θ), sinθ = 1/√N. N = 8 için en iyi tur sayısı 2.

**Faz kestirimi.** Şartlı faz kapıları açıyı "saat kolu" qubitlerine yazar (faz geri tepmesi). Her qubit bir öncekinin 2 katı açı alır, böylece her biri açının bir ikilik basamağını taşır. Ters QFT bu açıları ölçülebilir bir sayıya çevirir.

**Shor algoritması.** 7'nin kuvvetleri mod 15'te 4 adımda tekrar eder (periyot r = 4). Kuantum devre bu periyodu faz kestirimiyle bulur, sonra ebob(7² − 1, 15) = 3 ile çarpanlar hesaplanır.

## Sınırlamalar

- Tüm deneyler simülatörde (`AerSimulator`) çalıştırıldı, gerçek kuantum donanımında değil.
- Shor örneği bir oyuncak örnektir: "7 ile çarp, mod 15" kapısı N = 15 ve a = 7 için elle yazıldı. Gerçek Shor algoritmasında bu kısım her sayı için çalışan genel bir aritmetik devredir.
- Ölçümler 1000 atışla yapıldığı için sonuçlarda ±%3 civarında istatistiksel sapma olabilir.

## Kullanılan teknolojiler

Python, Qiskit, Qiskit Aer, NumPy, Matplotlib, FastAPI, Uvicorn, unittest

## Hazırlayan

İnan Deniz Türk, Hacettepe Üniversitesi Fizik Mühendisliği
GitHub: [inandenizturk](https://github.com/inandenizturk)
