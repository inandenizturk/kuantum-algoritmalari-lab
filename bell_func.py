# Bell çifti → (|00⟩ + |11⟩)/√2
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator



def bell_calistir(atis=1000):
    qc = QuantumCircuit(2, 2)  # 2 qubit, 2 klasik bit
    qc.h(0)  # q0'ı süperpozisyona sok
    qc.cx(0, 1)  # q1'i q0'a bağla
    qc.measure([0, 1], [0, 1])  # ikisini de ölç
    sim = AerSimulator()
    sonuc = sim.run(qc, shots=atis).result()
    sayim = sonuc.get_counts()  # sadece '00' ve '11'
    devre = str(qc.draw())
    return sayim, devre


if __name__ == "__main__":
    sayim, devre = bell_calistir()
    print(devre)
    print(sayim)