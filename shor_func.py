# Shor algoritması (oyuncak örnek): N = 15'i çarpanlarına ayır, a = 7
# Fikir: f(x) = 7^x mod 15 fonksiyonunun periyodu r'yi faz kestirimiyle bul,
#        sonra ebob(7^(r/2) ± 1, 15) ile çarpanları hesapla.
# q0..q3 = şalterler (sayaç, faz kestirimindeki gibi) | q4..q7 = lamba kaydı (|1⟩ = 0001)
from math import gcd
from fractions import Fraction
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

N = 15
A = 7
SAYAC = 4    # şalter sayısı → cetvelde 2^4 = 16 çizgi


def carp_7_mod15(us):
    # Lamba kaydını (4 qubit) 7 ile çarpar, mod 15. us kere tekrarlar → 7^us
    # (N = 15 ve a = 7 için hazır kapı dizisi; gerçek Shor'da bu kısım genel bir devredir)
    U = QuantumCircuit(4)
    for _ in range(us):
        U.swap(0, 1)
        U.swap(1, 2)
        U.swap(2, 3)
        for q in range(4):
            U.x(q)
    kapi = U.to_gate(label=f"7^{us} mod 15")
    return kapi.control()        # şartlı hali: şalter 1 ise çarp


def ters_qft(qc, n):
    # Faz kestirimindeki ters QFT'nin n qubitlik genel hali
    for q in range(n // 2):
        qc.swap(q, n - q - 1)
    for j in range(n):
        for m in range(j):
            qc.cp(-np.pi / 2 ** (j - m), m, j)
        qc.h(j)


def shor_calistir(atis=1000):
    qc = QuantumCircuit(SAYAC + 4, SAYAC)

    # 1) Hazırlık
    for q in range(SAYAC):
        qc.h(q)                  # şalterler → süperpozisyon
    qc.x(SAYAC)                  # lamba kaydı → |0001⟩ = 1

    # 2) Faz geri tepmesi: şalter k, kapıyı 2^k kere uygular (1, 2, 4, 8)
    for k in range(SAYAC):
        qc.append(carp_7_mod15(2 ** k), [k] + [SAYAC + i for i in range(4)])
    qc.barrier()

    # 3) Ters QFT ve ölçüm
    ters_qft(qc, SAYAC)
    qc.measure(range(SAYAC), range(SAYAC))

    # 4) Çalıştır
    sayim = AerSimulator().run(qc.decompose(reps=2), shots=atis).result().get_counts()
    devre = str(qc.draw())
    return sayim, devre


def periyot_ve_carpanlar(sayim):
    # Klasik kısım: ölçülen faz → periyot r → çarpanlar
    sonuclar = []
    for bit, adet in sorted(sayim.items(), key=lambda x: -x[1]):
        faz = int(bit, 2) / 2 ** SAYAC              # ölçülen açı (tur)
        r = Fraction(faz).limit_denominator(N).denominator
        satir = {"olcum": bit, "adet": adet, "faz": faz, "r": r, "carpanlar": None}
        # r gerçek periyot mu? (7^r mod 15 = 1 olmalı) ve çift mi?
        if pow(A, r, N) == 1 and r % 2 == 0:
            p = gcd(A ** (r // 2) - 1, N)
            if p not in (1, N):
                satir["carpanlar"] = (p, N // p)
        sonuclar.append(satir)
    return sonuclar


# Bu blok sadece dosya doğrudan çalıştırılınca çalışır
if __name__ == "__main__":
    sayim, devre = shor_calistir()
    print(devre)
    print(sayim)
    for s in periyot_ve_carpanlar(sayim):
        print(f"ölçüm {s['olcum']} ({s['adet']}) → faz {s['faz']:.2f} tur → r = {s['r']} → çarpanlar: {s['carpanlar']}")