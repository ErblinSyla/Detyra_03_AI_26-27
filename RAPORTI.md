# Raporti i Detyrës 3

## Qëllimi dhe pozicioni

Detyra analizon FEN-in `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1` në dy mënyra: me të bardhët në radhë dhe me të zinjtë në radhë. Pjesa tjetër e pozicionit mbahet e njëjtë. Përdorim rregullat ligjore të shahut dhe gjenerojmë të gjitha lëvizjet e lejuara nga pozicioni.

## Algoritmet

MiniMax kërkon deri në thellësinë e caktuar. Të bardhët zgjedhin vlerën më të lartë, të zinjtë më të ulët; në çdo gjethe përdoret funksioni heuristik. Alpha-Beta bën të njëjtën zgjedhje, por mban kufijtë alpha dhe beta. Kur një degë nuk mund ta ndryshojë më vendimin e prindit, ajo ndërpritet. Kjo ruan vlerën optimale të MiniMax në horizontin e njëjtë, duke vizituar zakonisht më pak pozicione.

## Funksioni i vlerësimit

Rezultati është në centipawn nga perspektiva e të bardhëve. Ai përfshin vlerat materiale të figurave, avancomin/ushtarin dhe qendrën për pozicionimin, afërsinë e mbretit ndaj mbretëreshës kundërshtare për sigurinë, lëvizshmërinë si avantazh pozicional, si dhe mat/rem. Të bardhët kërkojnë rezultat pozitiv, të zinjtë negativ. Vlerat janë heuristikë mësimore dhe nuk zëvendësojnë një motor të plotë shahu.

## Matjet eksperimentale

Tabela e matjeve reale nga ky ekzekutim gjendet më poshtë. Skedarët `results/results.csv` dhe `results/results.json` ruajnë edhe skenarin, PV dhe pikët. Ekzekuto `python chess_search.py` për t'i rigjeneruar në kompjuterin ku do të dorëzohet detyra.

| Skenari | Thellësia | Algoritmi | Nyjet | Koha (ms) | Lëvizja më e mirë | Pikët (cp) |
|:--|--:|:--|--:|--:|:--|--:|
| White to Move | 1 | MiniMax | 9 | 4.897 | Qxd5 | 973 |
| White to Move | 1 | Alpha-Beta | 9 | 6.494 | Qxd5 | 973 |
| White to Move | 2 | MiniMax | 214 | 96.830 | Qxd5 | 955 |
| White to Move | 2 | Alpha-Beta | 25 | 10.322 | Qxd5 | 955 |
| White to Move | 3 | MiniMax | 4,547 | 2,220.160 | Qxd5 | 1,008 |
| White to Move | 3 | Alpha-Beta | 245 | 113.730 | Qxd5 | 1,008 |
| White to Move | 4 | MiniMax | 109,986 | 54,143.027 | Qxd5 | 963 |
| White to Move | 4 | Alpha-Beta | 907 | 422.872 | Qxd5 | 963 |
| Black to Move | 1 | MiniMax | 29 | 16.636 | Qxf3+ | -1,002 |
| Black to Move | 1 | Alpha-Beta | 29 | 15.805 | Qxf3+ | -1,002 |
| Black to Move | 2 | MiniMax | 508 | 224.780 | Qxf3+ | 6 |
| Black to Move | 2 | Alpha-Beta | 161 | 82.100 | Qxf3+ | 6 |
| Black to Move | 3 | MiniMax | 12,720 | 6,333.937 | Qxd4 | -246 |
| Black to Move | 3 | Alpha-Beta | 2,841 | 1,449.116 | Qxd4 | -246 |
| Black to Move | 4 | MiniMax | 289,748 | 146,480.949 | Qxd4 | -100 |
| Black to Move | 4 | Alpha-Beta | 15,621 | 7,494.982 | Qxd4 | -100 |

Këto matje për Alpha-Beta përdorin rendin e parazgjedhur të lëvizjeve dhe nuk kanë heuristikë të veçantë për renditjen. Për këtë pozicion, numri i nyjeve u ul deri në rreth 99% në disa nivele të thella; koha e ekzekutimit tregon të njëjtin përfitim në këtë kompjuter. Në thellësinë 1, algoritmi nuk ka ende mundësi të presë degë, prandaj nyjet janë të barabarta.

Matja e kohës varet nga pajisja dhe ngarkesa e saj; krahasimet kohore duhen bërë në të njëjtin kompjuter. Nyje quhet çdo thirrje rekursive, përfshirë rrënjën. Në implementimin aktual gjenerimi i lëvizjeve ruan rendin e bibliotekës dhe është i njëjtë për të dy algoritmet.

## Si lexohen rezultatet

Për secilin skenar dhe thellësi, krahaso rezultatin dhe lëvizjen MiniMax me Alpha-Beta. Pritet që rezultati optimal të jetë i njëjtë (mund të ketë lëvizje alternative me të njëjtën vlerë), ndërsa Alpha-Beta të ketë më pak nyje. Thellësi më e madhe rrit numrin e pozicioneve dhe e bën zgjedhjen të varet nga më shumë përgjigje kundërshtare. PV është linja më e mirë vetëm brenda horizontit të kërkuar.

## Kufizime

Kërkimi është me thellësi fikse, pa iterative deepening, transposition table apo qetësim taktik; prandaj PV dhe vlerësimi nuk janë analizë e plotë e fundit të lojës. Koha për një pozicion kaq të vogël mund të jetë e ulët dhe të luhatet. Për këtë arsye nyjet janë krahasimi më i qëndrueshëm i kursimit nga pruning.
