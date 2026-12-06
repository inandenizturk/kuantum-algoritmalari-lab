# Kuantum ışınlanma: q0'daki mektubu Bob'un q2'sine aktarır
# q0 = mektup (Alice) | q1 = çiftin Alice'teki yarısı | q2 = çiftin Bob'daki yarısı
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator


def isinlanma_calistir(atis=1000):
    qc = QuantumCircuit(3, 3)

    # Adım 1: mektubu hazırla
    qc.x(0)          # q0 → |1⟩

    # Adım 2: Alice ile Bob arasında Bell çifti (kuantum kablo)
    qc.h(1)
    qc.cx(1, 2)
    qc.barrier()

    # Adım 3: Alice'in hamlesi (mektubu kabloya bağla, işaret bilgisini çöz)
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier()

    # Adım 4: Bob'un düzeltmeleri (ertelenmiş ölçüm)
    qc.cx(1, 2)      # q1 = 1 ise q2'ye X (bit düzeltmesi)
    qc.cz(0, 2)      # q0 = 1 ise q2'ye Z (işaret düzeltmesi)

    # Adım 5: Bob ölçer
    qc.measure(2, 2)

    # Çalıştır, sonuçları ve şemayı geri ver
    sim = AerSimulator()
    sonuc = sim.run(qc, shots=atis).result()
    sayim = sonuc.get_counts()   # beklenen: {'100': 1000}
    devre = str(qc.draw())
    return sayim, devre


# Bu blok sadece dosya doğrudan çalıştırılınca çalışır (web.py import edince çalışmaz)
if __name__ == "__main__":
    sayim, devre = isinlanma_calistir()
    print(devre)
    print(sayim)