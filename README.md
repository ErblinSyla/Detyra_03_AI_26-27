# Detyra 3 – MiniMax dhe Alpha-Beta në shah

Projekt Python për analizimin e pozicionit endgame të dhënë në detyrë, si për White to Move ashtu edhe për Black to Move. Implementimi përdor `python-chess` vetëm për FEN, lëvizjet ligjore, SAN dhe gjendjet terminale; MiniMax dhe Alpha-Beta janë implementuar në `chess_search.py`.

## Ekzekutimi

```powershell
python -m pip install -r requirements.txt
python chess_search.py
```

Komanda parazgjedhje analizon thellësitë 1–4 për të dy skenarët, me të dy algoritmet. CSV dhe JSON me rezultatet reale krijohen te `results/`. Thellësitë mund të ndryshohen, p.sh. `python chess_search.py --depths 1 2 3 --output results`.

## Si numërohen nyjet

Një nyje është çdo pozicion që viziton rekursioni, përfshirë pozicionin rrënjë dhe pozicionet në thellësinë e fundit. Nyjet e terminalit të parakohshëm gjithashtu numërohen. Kështu krahasimi i algoritmeve përdor të njëjtin përkufizim.

## Vlerësimi

Rezultati raportohet në centipawn nga këndvështrimi i të bardhëve: material (ushtar 100, kalë 320, oficer 330, torë 500, mbretëreshë 900), avancimi i ushtarëve, centralizimi i figurave, siguria e mbretit, lëvizshmëria dhe mat/remi. Pozitiv do të thotë avantazh i të bardhëve. Në MiniMax të bardhët maksimizojnë dhe të zinjtë minimizojnë.

## Interpretimi i rezultateve

Në të njëjtën thellësi dhe pozicion, MiniMax dhe Alpha-Beta duhet të japin të njëjtin rezultat optimal. Alpha-Beta zakonisht viziton më pak nyje; koha mund të luhatet nga zhurma e sistemit dhe madhësia e vogël e këtij pozicioni. PV është linja më e mirë sipas funksionit heuristik në horizontin e kërkimit, jo garanci për rezultat loje deri në fund.

## Dorëzimi

Skedari `RAPORTI.md` shpjegon algoritmet, gjetjet e matjeve dhe kufizimet. Tabela e plotur gjenerohet pas ekzekutimit dhe ruhet te `results/results.csv`.
