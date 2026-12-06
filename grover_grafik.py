# Grover, N = 8: tur sayısına göre başarı olasılığı (teori vs ölçüm)
# Teori: P(k) = sin²((2k+1)θ),  sinθ = 1/√N
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def kahin(qc):
    # 111 kutusunu işaretle
    qc.ccz(0, 1, 2)


def difuzor(qc):
    # Ortalamaya göre aynala: H → X → CCZ → X → H
    for q in range(3):
        qc.h(q)
    for q in range(3):
        qc.x(q)
    qc.ccz(0, 1, 2)
    for q in range(3):
        qc.x(q)
    for q in range(3):
        qc.h(q)


def basari_orani(tur_sayisi):
    # Devreyi verilen tur sayısıyla kur, 111'in çıkma oranını döndür
    qc = QuantumCircuit(3, 3)
    for q in range(3):
        qc.h(q)
    for tur in range(tur_sayisi):
        kahin(qc)
        difuzor(qc)
    qc.measure([0, 1, 2], [0, 1, 2])
    sayim = AerSimulator().run(qc, shots=1000).result().get_counts()
    return sayim.get("111", 0) / 1000


# Ölçüm: 0'dan 6'ya kadar tur
turlar = range(7)
olcum = []
for k in turlar:
    olcum.append(basari_orani(k))

print("Ölçülen başarı oranları:", olcum)

# Teori
N = 8
teta = np.arcsin(1 / np.sqrt(N))
k_teori = np.linspace(0, 6, 100)
teori = np.sin((2 * k_teori + 1) * teta) ** 2

# Grafik
plt.plot(k_teori, teori, label="Teori: sin²((2k+1)θ)")
plt.plot(turlar, olcum, "o", label="Ölçüm (Qiskit)")
plt.xlabel("Tur sayısı")
plt.ylabel("111 bulunma olasılığı")
plt.title("Grover, N = 8")
plt.legend()
plt.savefig("grover_grafik.png", dpi=150)   # show'dan ÖNCE
plt.show()