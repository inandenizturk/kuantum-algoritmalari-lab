from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from bell_func import bell_calistir
from isinlanma_func import isinlanma_calistir
from grover8_func import grover_calistir
from faz_kestirimi_func import faz_calistir
from shor_func import shor_calistir, periyot_ve_carpanlar
import numpy as np
from chsh_func import chsh_calistir

app = FastAPI()


def sayfa(baslik, icerik):
    return f"""
    <!DOCTYPE html>
    <html lang="tr">
    <head>
      <meta charset="utf-8">
      <title>{baslik}</title>
      <style>
        body {{ font-family: sans-serif; max-width: 860px; margin: 30px auto; padding: 0 16px; line-height: 1.6;
        background: #0d1117; color: #e6edf3; }}
        a    {{ color: #58a6ff; }}
        h1   {{ color: #7ee787; text-shadow: 0 0 8px #7ee78780; }}
        pre  {{ background: #161b22; color: #7ee787; padding: 12px; overflow-x: auto;
        border: 1px solid #30363d; border-radius: 6px; }}
.not {{ background: #12261e; padding: 10px 14px; border-left: 4px solid #1D9E75; }}    
      </style>
    </head>
    <body>
      <p><a href="/">← Ana sayfa</a></p>
      <h1>{baslik}</h1>
      {icerik}
    </body>
    </html>
    """


@app.get("/", response_class=HTMLResponse)
def ana_sayfa():
    return sayfa("Kuantum Algoritmaları Laboratuvarı", """
      <p>Qiskit ile simüle edilen altı kuantum deneyi. Bir başlığa tıkla, deney çalışsın.</p>
      <ul>
        <li><a href="/bell">Bell Çifti</a></li>
        <li><a href="/isinlanma">Kuantum Işınlanma</a></li>
        <li><a href="/grover">Grover Arama</a></li>
        <li><a href="/faz">Faz Kestirimi</a></li>
        <li><a href="/chsh">CHSH Testi</a></li>
        <li><a href="/shor">Shor Algoritması</a></li>
      </ul>
    """)


@app.get("/bell", response_class=HTMLResponse)
def bell_sayfasi():
    sayim, devre = bell_calistir()
    return sayfa("Bell Çifti", f"""
      <p class="not">İki madeni para düşün: ayrı ayrı rastgele düşüyorlar
      ama hep <b>aynı</b> yüzü gösteriyorlar. Sadece 00 ve 11 çıkıyor.</p>
      <p><b>Sonuç (1000 ölçüm):</b> {sayim}</p>
      <pre>{devre}</pre>
    """)


@app.get("/isinlanma", response_class=HTMLResponse)
def isinlanma_sayfasi():
    sayim, devre = isinlanma_calistir()
    return sayfa("Kuantum Işınlanma", f"""
      <p class="not">Alice'in mektubu (q0), kendisi gönderilmeden Bob'un qubitine (q2) aktarılıyor.
      Kullanılan: önceden paylaşılmış bir dolanık çift ve 2 bitlik bir "telefon".
      Bob'un qubiti her seferinde 1 olmalı.</p>
      <p><b>Sonuç (1000 ölçüm):</b> {sayim}</p>
      <pre>{devre}</pre>
    """)


@app.get("/grover", response_class=HTMLResponse)
def grover_sayfasi():
    sayim, devre = grover_calistir()
    return sayfa("Grover Arama", f"""
      <p class="not">8 kutudan birinde hazine (111) var. Klasik bilgisayar ortalama 4-5 kutu açar,
      Grover 2 turda yaklaşık %94 olasılıkla buluyor.</p>
      <p><b>Sonuç (1000 ölçüm):</b> {sayim}</p>
      <pre>{devre}</pre>
    """)


@app.get("/faz", response_class=HTMLResponse)
def faz_sayfasi():
    sayim, devre = faz_calistir(np.pi / 2)
    return sayfa("Faz Kestirimi", f"""
      <p class="not">Bir kapı qubiti gizli bir açı kadar döndürüyor. İki "saat kolu" qubiti ve
      ters QFT ile bu açıyı ölçerek buluyoruz. Gizli açı ¼ tur, beklenen sonuç 01.</p>
      <p><b>Sonuç (1000 ölçüm):</b> {sayim}</p>
      <pre>{devre}</pre>
    """)


@app.get("/chsh", response_class=HTMLResponse)
def chsh_sayfasi():
    S = chsh_calistir()
    return sayfa("CHSH Testi", f"""
      <p class="not">Klasik dünyada S en fazla 2 olabilir. Kuantum mekaniği 2.83'e kadar izin veriyor.
      2'nin üstü, dolanıklığın klasik fizikle açıklanamayacağını gösterir.</p>
      <p><b>Ölçülen S:</b> {S:.3f} (teori: 2.828)</p>
    """)


@app.get("/shor", response_class=HTMLResponse)
def shor_sayfasi():
    sayim, devre = shor_calistir()
    sonuclar = periyot_ve_carpanlar(sayim)
    return sayfa("Shor Algoritması (N = 15)", f"""
      <p class="not">7'nin kuvvetleri mod 15'te 1, 7, 4, 13, 1... diye 4 adımda tekrar ediyor (periyot r = 4).
      Kuantum devre bu periyodu faz kestirimiyle buluyor, sonra 15 = 3 × 5 hesaplanıyor.</p>
      <p><b>Sonuç (1000 ölçüm):</b> {sayim}</p>
      <p><b>Çarpanlar:</b> {sonuclar}</p>
      <pre>{devre}</pre>
    """)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
