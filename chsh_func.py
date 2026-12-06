# CHSH testi: dolanıklığın klasik fizikle açıklanamadığını gösterir
# Klasik sınır: |S| <= 2   Kuantum: S en fazla 2√2 ≈ 2.83
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def korelasyon(aci_a, aci_b, atis=1000):
    # Bell çifti kur
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    # ölçüm yönlerini ayarla (θ yönünde ölçmek = -θ döndürüp Z ölçmek)
    qc.ry(-aci_a, 0)
    qc.ry(-aci_b, 1)
    qc.measure([0, 1], [0, 1])

    sayim = AerSimulator().run(qc, shots=atis).result().get_counts(qc)
    ayni = sayim.get("00", 0) + sayim.get("11", 0)
    farkli = sayim.get("01", 0) + sayim.get("10", 0)
    return (ayni - farkli) / atis


def chsh_calistir(atis=1000):
    # 1) Tek ölçüm: en iyi açılar
    a = 0
    a2 = np.pi / 2
    b = np.pi / 4
    b2 = -np.pi / 4

    S = (korelasyon(a, b, atis) + korelasyon(a, b2, atis)
         + korelasyon(a2, b, atis) - korelasyon(a2, b2, atis))
    return S                      # ~2.83 bekleniyor, 2'den büyük → kuantum!


def chsh_grafik(dosya="chsh_grafik.png", atis=1000, goster=False):
    # 2) Grafik: açıya göre S
    tetalar = np.linspace(0, np.pi / 2, 19)
    S_olcum = []
    for teta in tetalar:
        s = (korelasyon(0, teta, atis) + korelasyon(0, -teta, atis)
             + korelasyon(2 * teta, teta, atis) - korelasyon(2 * teta, -teta, atis))
        S_olcum.append(s)

    S_teori = 3 * np.cos(tetalar) - np.cos(3 * tetalar)

    plt.figure()
    plt.plot(np.degrees(tetalar), S_teori, label="Teori: 3cosθ − cos3θ")
    plt.plot(np.degrees(tetalar), S_olcum, "o", label="Ölçüm (Qiskit)")
    plt.axhline(2, color="red", linestyle="--", label="Klasik sınır (S = 2)")
    plt.xlabel("θ (derece)")
    plt.ylabel("S")
    plt.title("CHSH testi")
    plt.legend()
    plt.savefig(dosya, dpi=150)   # her zaman dosyaya kaydet
    if goster:
        plt.show()                # tek başına çalıştırınca ekranda da göster
    plt.close()
    return dosya                  # kaydedilen resmin adı


# Bu blok sadece dosya doğrudan çalıştırılınca çalışır (web.py import edince çalışmaz)
if __name__ == "__main__":
    S = chsh_calistir()
    print("S =", S)
    print("Grafik kaydedildi:", chsh_grafik(goster=True))