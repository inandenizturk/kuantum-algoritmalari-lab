import unittest
import numpy as np
from bell_func import bell_calistir
from ogrenme_adimlari.isinlanma_func import isinlanma_calistir
from grover8_func import grover_calistir
from faz_kestirimi_func import faz_calistir
from chsh_func import chsh_calistir


class KuantumTestleri(unittest.TestCase):

    def test_bell_sadece_00_ve_11(self):
        sayim, devre = bell_calistir()
        # 01 ve 10 hiç çıkmamalı
        self.assertEqual(sayim.get("01", 0), 0)
        self.assertEqual(sayim.get("10", 0), 0)

    def test_isinlanma_her_zaman_1(self):
        sayim, devre = isinlanma_calistir()
        # 1000 ölçümün hepsi '100' olmalı
        self.assertEqual(sayim.get("100", 0), 1000)

    def test_grover_hazineyi_bulur(self):
        sayim, devre = grover_calistir(2)
        # 111 en az %85 çıkmalı (teori %94)
        self.assertGreater(sayim.get("111", 0), 850)

    def test_faz_ceyrek_tur(self):
        sayim, devre = faz_calistir(np.pi / 2)
        # ¼ tur → '01' okunmalı
        self.assertEqual(sayim.get("01", 0), 1000)

    def test_chsh_klasik_siniri_asar(self):
        S = chsh_calistir()
        # S, klasik sınır 2'den büyük olmalı
        self.assertGreater(S, 2)


if __name__ == "__main__":
    unittest.main()