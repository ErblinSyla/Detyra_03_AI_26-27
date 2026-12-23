# Raporti i Detyrës 3

## Pozicioni dhe qëllimi

FEN-i i dhënë është `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`. Analizohen dy skenarë duke ndryshuar vetëm radhën e lojës. Qëllimi është të gjendet lëvizja optimale brenda horizontit të kërkimit dhe të krahasohet kostoja e dy algoritmeve.

## Algoritmet

MiniMax viziton lëvizjet ligjore deri në thellësinë e kërkuar ose deri në një gjendje terminale. Të bardhët maksimizojnë pikët, ndërsa të zinjtë i minimizojnë. Alpha-Beta përdor të njëjtin rend lëvizjesh dhe ruan kufijtë alpha dhe beta. Kur alpha bëhet më i madh ose i barabartë me beta, degët e mbetura të atij nyji ndërpriten. Vlera optimale në të njëjtën thellësi ruhet.

## Funksioni i vlerësimit

Pikët janë në centipawn nga perspektiva e të bardhëve. Materiali vlerësohet me 100 për ushtarin, 320 për kalin, 330 për oficerin, 500 për torën dhe 900 për mbretëreshën. Pozicionimi shpërblen avancimin e ushtarëve dhe centralizimin e disa figurave. Siguria e mbretit merr parasysh afërsinë e mbretëreshës kundërshtare dhe shahun aktual. Diferenca e lëvizshmërisë pseudo-ligjore jep një term të vogël pozicional. Mati merr vlerë ±100000 dhe remi 0.

## Matjet

Çdo nyje përfaqëson një thirrje të kërkimit, duke përfshirë rrënjën dhe gjethet. Koha matet me `time.perf_counter()` dhe raportohet në milisekonda. Tabela dhe skedarët në `results/` vijnë nga një ekzekutim i plotë në këtë kompjuter.

| Skenari | Thellësia | Algoritmi | Nyjet | Koha (ms) | Lëvizja | PV | Pikët (cp) |
|:--|--:|:--|--:|--:|:--|:--|--:|
| White to Move | 1 | MiniMax | 9 | 4.779 | Qxd5 | 1. Qxd5 | 973 |
| White to Move | 1 | Alpha-Beta | 9 | 4.249 | Qxd5 | 1. Qxd5 | 973 |
| White to Move | 2 | MiniMax | 214 | 97.399 | Qxd5 | 1. Qxd5 f5 | 955 |
| White to Move | 2 | Alpha-Beta | 25 | 10.346 | Qxd5 | 1. Qxd5 f5 | 955 |
| White to Move | 3 | MiniMax | 4,547 | 2178.065 | Qxd5 | 1. Qxd5 f6 2. Qf7+ | 1008 |
| White to Move | 3 | Alpha-Beta | 245 | 113.046 | Qxd5 | 1. Qxd5 f6 2. Qf7+ | 1008 |
| White to Move | 4 | MiniMax | 109,986 | 50606.873 | Qxd5 | 1. Qxd5 f5 2. Qe5+ Kg8 | 963 |
| White to Move | 4 | Alpha-Beta | 907 | 408.462 | Qxd5 | 1. Qxd5 f5 2. Qe5+ Kg8 | 963 |
| Black to Move | 1 | MiniMax | 29 | 10.890 | Qxf3+ | 1...Qxf3+ | -1002 |
| Black to Move | 1 | Alpha-Beta | 29 | 9.929 | Qxf3+ | 1...Qxf3+ | -1002 |
| Black to Move | 2 | MiniMax | 508 | 242.654 | Qxf3+ | 1...Qxf3+ 2. Kxf3 | 6 |
| Black to Move | 2 | Alpha-Beta | 161 | 69.873 | Qxf3+ | 1...Qxf3+ 2. Kxf3 | 6 |
| Black to Move | 3 | MiniMax | 12,720 | 5981.296 | Qxd4 | 1...Qxd4 2. Kh3 Qxf2 | -246 |
| Black to Move | 3 | Alpha-Beta | 2,841 | 1415.853 | Qxd4 | 1...Qxd4 2. Kh3 Qxf2 | -246 |
| Black to Move | 4 | MiniMax | 289,748 | 135662.590 | Qxd4 | 1...Qxd4 2. Kh3 Qd7+ 3. Qf5 | -100 |
| Black to Move | 4 | Alpha-Beta | 15,621 | 6980.790 | Qxd4 | 1...Qxd4 2. Kh3 Qd7+ 3. Qf5 | -100 |

## Krahasimi i performancës

Ulja e nyjeve llogaritet me `(MiniMax − Alpha-Beta) / MiniMax × 100`. Ulja e kohës llogaritet në të njëjtën mënyrë duke përdorur kohët e matura.

| Skenari | Thellësia | Ulja e nyjeve | Ulja e kohës |
|:--|--:|--:|--:|
| White to Move | 1 | 0.00% | 11.09% |
| White to Move | 2 | 88.32% | 89.38% |
| White to Move | 3 | 94.61% | 94.81% |
| White to Move | 4 | 99.18% | 99.19% |
| Black to Move | 1 | 0.00% | 8.82% |
| Black to Move | 2 | 68.31% | 71.20% |
| Black to Move | 3 | 77.67% | 76.33% |
| Black to Move | 4 | 94.61% | 94.85% |

Në të gjitha çiftet pikët dhe lëvizja e parë përputhen. Në thellësinë 1 numri i nyjeve është i njëjtë. Në thellësitë më të mëdha, Alpha-Beta ndërpret degë dhe ul ndjeshëm numrin e nyjeve në këtë pozicion. Koha në nivelet e shkurtra mund të luhatet për shkak të ngarkesës së sistemit. Me rritjen e thellësisë, MiniMax analizon shumë më tepër pozicione dhe kostoja rritet.

## Përfundimi dhe kufizimet

Alpha-Beta ruajti rezultatin optimal të MiniMax në të gjitha matjet dhe uli numrin e nyjeve në thellësitë 2–4. PV tregon vijën e zgjedhur brenda horizontit të kërkimit. Vlerësimi është heuristik dhe kërkimi ka thellësi fikse, ndaj rezultatet mund të ndryshojnë në thellësi të tjera. Matjet kohore varen nga pajisja dhe mund të ndryshojnë në ekzekutime të përsëritura.
