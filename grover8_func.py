# Grover arama algoritması (N = 8 kutu, 3 qubit)
# Hazine: 111 kutusu. En iyi tur ≈ (π/4)·√8 ≈ 2.22 → 2 tur, başarı ~%94
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def kahin(qc):
    # 111 kutusunu işaretle: üçü de 1 ise işareti - yap
    qc.ccz(0, 1, 2)


def difuzor(qc):
    # Ortalamaya göre aynala: H → X → CCZ → X → H (sandviç)
    for q in range(3):
        qc.h(q)
    for q in range(3):
        qc.x(q)
    qc.ccz(0, 1, 2)
    for q in range(3):
        qc.x(q)
    for q in range(3):
        qc.h(q)


def grover_calistir(tur_sayisi=2, atis=1000):
    qc = QuantumCircuit(3, 3)

    # Adım 1: 8 kutuyu aynı anda aç (her kutu %12.5)
    for q in range(3):
        qc.h(q)

    # Adım 2 + 3: kâhin + difüzör, tur_sayisi kadar
    for tur in range(tur_sayisi):
        kahin(qc)
        difuzor(qc)

    qc.measure([0, 1, 2], [0, 1, 2])

    # Çalıştır, sonuçları ve şemayı geri ver
    sim = AerSimulator()
    sonuc = sim.run(qc, shots=atis).result()
    sayim = sonuc.get_counts()   # beklenen (2 tur): '111' ~945 civarı
    devre = str(qc.draw())
    return sayim, devre


# Bu blok sadece dosya doğrudan çalıştırılınca çalışır (web.py import edince çalışmaz)
if __name__ == "__main__":
    sayim, devre = grover_calistir()
    print(devre)
    print(sayim)