# Faz kestirimi (QPE), 2 şalter qubiti
# Amaç: P(φ) kapısının gizli açısını ölçerek bulmak.
# q0 = şalter 1 (açı φ yazılır), q1 = şalter 2 (açı 2φ yazılır), q2 = lamba (|1⟩)
# 2 şalter → cetvelde 4 çizgi: 0, ¼, ½, ¾ tur
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def faz_calistir(aci, atis=1000):
    # aci: gizli açı (radyan). Örnek: 0, np.pi/2, np.pi, 3*np.pi/2

    qc = QuantumCircuit(3, 2)    # 3 qubit, 2 klasik bit (sadece şalterler ölçülür)

    # 1) Hazırlık
    qc.x(2)              # lamba → |1⟩
    qc.h(0)              # şalter 1 → süperpozisyon
    qc.h(1)              # şalter 2 → süperpozisyon

    # 2) Faz geri tepmesi: açılar şalterlerin üstüne yazılır
    qc.cp(aci, 0, 2)          # şalter 1 → lamba, kapı 1 kere → φ
    qc.cp(2 * aci, 1, 2)      # şalter 2 → lamba, kapı 2 kere → 2φ (açılar toplanır)
    qc.barrier()

    # 3) Ters QFT: saat kollarını sayıya çevir
    qc.swap(0, 1)             # bit sırasını düzelt
    qc.h(0)                   # hızlı kolu oku (0 ya da ½ tur)
    qc.cp(-np.pi / 2, 0, 1)   # okunan 1 ise diğer kolu ¼ tur geri al
    qc.h(1)                   # düzeltilmiş kolu oku

    # 4) Ölçüm
    qc.measure([0, 1], [0, 1])

    # 5) Çalıştır, sonuçları ve şemayı geri ver
    sayim = AerSimulator().run(qc, shots=atis).result().get_counts()
    devre = str(qc.draw())
    return sayim, devre


# Bu blok sadece dosya doğrudan çalıştırılınca çalışır (web.py import edince çalışmaz)
if __name__ == "__main__":
    aci = np.pi / 2      # gizli açı: ¼ tur

    sayim, devre = faz_calistir(aci)
    print(devre)
    print(sayim)

    # Sonucu açıya çevir: okunan sayı / 4 = tur
    en_cok = max(sayim, key=sayim.get)
    sayi = int(en_cok, 2)
    print("Okunan:", en_cok, "→", sayi, "/ 4 tur =", sayi / 4, "tur")
    print("Gerçek açı:", aci / (2 * np.pi), "tur")