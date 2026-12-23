# Detyra 3 – MiniMax dhe Alpha-Beta në shah

Analiza e pozicionit të detyrës për të bardhët dhe të zinjtë në radhë. Algoritmet MiniMax dhe Alpha-Beta janë implementuar në `chess_search.py`. Biblioteka `python-chess` përdoret për FEN, gjenerimin e lëvizjeve ligjore, shënimin SAN dhe gjendjet terminale.

## Ekzekutimi në Windows

Hap PowerShell në dosjen e projektit dhe ekzekuto komandat e mëposhtme me Python 3.10 ose më të ri të instaluar.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe chess_search.py
```

Nëse komanda `python` nuk njihet, provo `py -3 -m venv .venv` për hapin e parë. Kërkimi i plotë në thellësinë 4 mund të zgjasë disa minuta. Rezultatet shfaqen në terminal dhe ruhen te `results/results.csv` dhe `results/results.json`. Ekzekutimi i ri i mbishkruan këta dy skedarë.

Për një ekzekutim më të shkurtër pa mbishkruar matjet e dorëzimit përdor

```powershell
.\.venv\Scripts\python.exe chess_search.py --depths 1 2 --output results_demo
```

## Rezultatet dhe raporti

`RAPORTI.md` përmban tabelën e matjeve, krahasimin dhe interpretimin. CSV dhe JSON përmbajnë skenarin, thellësinë, algoritmin, nyjet, kohën në ms, lëvizjen, variacionin kryesor (PV) dhe pikët në centipawn.

Një nyje është çdo pozicion i vizituar nga rekursioni, përfshirë rrënjën. Pikët pozitive favorizojnë të bardhët. PV përshkruan linjën më të mirë brenda thellësisë së kërkuar. Koha varet nga kompjuteri dhe ngarkesa e tij.
