# Zateplení bytového domu — výpočet optimální tloušťky

*Vygenerováno modelem v tomto repozitáři, 2026-06-12. Ceny v úrovni 2026 vč. DPH.*

## Doporučení (TL;DR)

| Konstrukce | Doporučená skladba | U po [W/m²K] |
|---|---|---|
| **Fasáda (předek + zadek)** | **šedý EPS 18–20 cm** (ETICS) | 0,14–0,15 |
| **Plochá střecha (45 m²)** | **EPS 22–24 cm** + spádové klíny, nová hydroizolace | 0,14 |
| **Šikmina podkroví** | **PUR/strop — viz varianta níže** | 0,16 |
| Okna | trojskla U_w ≤ 0,8 (už plánováno) | 0,8 |

- Ekonomické optimum fasády vychází **23–24 cm**, ale křivka je od **18 cm prakticky plochá** (rozdíl do 1 % celkových nákladů v pásmu 18–30 cm). Prakticky doporučuji **18–20 cm šedého EPS**: levnější detaily ostění, kratší kotvy, menší problémy s římsami a parapety, a tepelně už jste na pasivním standardu (U ≈ 0,15).
- **Minerální vata vyjde za 30 let o ~115 tis. Kč dráž** při stejném efektu (20 cm MW ≈ 18 cm šedý EPS). Protože požární výška domu zůstává díky zapuštěnému přízemí pod 12 m, EPS je legální i praktická volba. Vata má smysl jen pokud chcete paropropustnou fasádu nebo to požární řešení projektant posoudí jinak.
- Jedna tloušťka na celou fasádu stačí — rozdíl mezi úseky 38 a 60 cm zdiva je po zateplení zanedbatelný (U 0,145 vs. 0,135).

## Co to udělá s domem (celý dům, 285 m² vytápěné plochy)

| Krok | Potřeba tepla | Plyn ročně* |
|---|---|---|
| Dnes (stará okna, bez izolace) | 42 MWh/rok (148 kWh/m²) | ~125 tis. Kč |
| Jen trojskla | 35 MWh/rok | ~104 tis. Kč |
| + fasáda 18 cm EPS | 16 MWh/rok | ~46 tis. Kč |
| + plochá střecha 24 cm | 12 MWh/rok | ~37 tis. Kč |
| + šikmina/podkroví | **11 MWh/rok (37 kWh/m²)** | **~32 tis. Kč** |

*\* plyn 2,6 Kč/kWh, účinnost soustavy 88 %. Na byt tedy po rekonstrukci vychází vytápění řádově 5–8 tis. Kč/rok.*

- **Investice do zateplení ~0,5 mil. Kč** (fasáda ~190 m² × ~1 850 Kč/m² ≈ 350 tis., střecha ~75 tis., podkroví ~20 tis.).
- **Úspora ~70 tis. Kč/rok → prostá návratnost ~6 let.** I při levném plynu (2,0 Kč/kWh) zůstává optimum 20 cm — tloušťka je vůči ceně energie necitlivá, protože každý cm navíc stojí jen ~25 Kč/m².
- Návrhová tepelná ztráta klesne z ~19 kW na **~7 kW (-12 °C), tj. ~1,4 kW na byt**.

## Podkroví — budoucí 1kk (aktualizace 2026-06-12)

Záměr: podkroví časem přestavět na malou bytovou jednotku, tašky se budou měnit. Pak platí:

- **Při výměně tašek nechat udělat difuzně otevřenou pojistnou hydroizolaci (DHV) + kontralatě.** To je celá „příprava na zateplení“ — stojí pár stovek Kč/m² navíc a umožní kdykoli později izolovat zevnitř (vata mezi/pod krokve, nebo stříkaná pěna bezpečně na fólii, nikdy na tašky).
- Ještě lepší, pokud se dělá celé přestřešení naráz: **nadkrokevní PIR 14–16 cm** (λ ≈ 0,022 → U ≈ 0,15). Neubírá vnitřní výšku (v podkroví drahou), krokve zůstanou přiznané, parotěsná rovina je spojitá. Alternativa zevnitř: vata mezi + pod krokvemi celkem 24–28 cm, nebo stříkaná pěna 20–24 cm na DHV.
- Cíl pro obytnou šikminu: U ≤ 0,24 povinně, **mířit na ~0,15–0,16** (cm navíc jsou u šikminy levné a místnost pod plechem/taškami jinak v létě přehřívá).
- Jako obytná místnost podkroví přidá ~15 m² vytápěné plochy; na ztrátách domu to po zateplení udělá jen pár set wattů — **vytápění 1kk vyřeší elektrický přímotop/topný žebřík, plyn tam netahejte**. Odpadá zateplování stropu a stěny mezi bytem a podkrovím.
- Nezapomenout na větrání 1kk (viz níže) a denní světlo (střešní okno — kvalitní trojsklo, je to největší ztráta šikminy).

## Větrání po zateplení

Po trojsklech + fasádě bude dům těsný; bez řešení větrání stoupne vlhkost a hrozí plísně v koutech a ostěních. Větrání se po zateplení stane největší jednotlivou ztrátou (~polovina). Varianty spočtené modelem (celý dům):

| Varianta | Plyn/rok | Investice | Poznámka |
|---|---|---|---|
| Okna/štěrbiny, ruční větrání (n=0,45) | ~32 tis. Kč | ~0 | minimum, závisí na disciplíně |
| Hygroregulované podtlakové větrání | ~29 tis. Kč | ~5–10 tis./byt | štěrbiny v oknech + hygrostat ventilátory |
| Decentrální rekuperace (η~75 %) | ~15 tis. Kč | ~40–50 tis./byt | úspora ~3,5 tis. Kč/byt·rok |

**Doporučení:**

1. **Minimum (udělat vždy):** koupelna/WC ventilátor s hygrostatem a doběhem, digestoř s odtahem ven, mřížky nebo podříznuté dveře. K tomu **hygroregulované větrací štěrbiny v nových oknech** (např. Aereco) — *toto je nutné rozhodnout před objednávkou oken*.
2. **Komfortní varianta:** párové decentrální rekuperační jednotky do obvodové zdi (push-pull, 1 pár na byt). Zdivo 45–60 cm je pro vestavbu ideální, jádrový vrt ⌀160–180 mm. Návratnost ~12–15 let, ale hlavní přínos je komfort: čerstvý vzduch bez otevírání oken do ulice, žádné plísně, filtr prachu. Vybírat tiché jednotky (< 25 dB v ložnici). **Pokud jdete touto cestou, štěrbiny do oken obytných místností neobjednávat** — jednotky si výměnu řídí samy.
   - **Obě jednotky páru lze dát jen na zadní (dvorní) fasádu** — jedna do každé zadní místnosti, venkovní vyústění s rozestupem ≥ ~2 m. Stejná fasáda = stejný tlak větru na obě jednotky (průtoky se nerozhodí) a nasávání ze dvora je tišší a čistší než z ulice. Přední pokoj pak větrá kaskádou: mřížka/podříznuté dveře → chodba → odtah v koupelně. Pokud je vepředu ložnice, kde se spí za zavřenými dveřmi, měla by vlastní jednotku (jedna nenápadná mřížka ⌀160 na přední fasádě).
   - **Jádrové vrty udělat před/při zateplování fasády**, i kdyby se jednotky osazovaly později (vrt lze dočasně zaslepit). Dodatečné vrtání skrz hotový ETICS riskuje poškození fasády a tepelné mosty kolem prostupu.
3. Centrální rekuperaci per byt nedoporučuji: rozvody v trámových stropech při 2,9 m světlé výšky jsou velký zásah a v 60m² bytě nepřinese proti decentrálu nic navíc.

## Vytápění (vedlejší úkol)

Váš plán **kondenzační kotel do každého bytu + radiátory je rozumný a administrativně nejjednodušší** (každý byt si měří a platí své). K tomu tři poznámky:

- Po zateplení je ztráta bytu ~1,4 kW — **kotle dimenzuje TUV, ne topení**. Berte nejmenší kombinované kondenzační kotle (modulace od ~2 kW); cokoliv většího bude cyklovat.
- **Radiátory navrhněte na nízký spád 50/40 °C.** Po zateplení vyjdou stále malé, kondenzační kotel poběží efektivně — a hlavně si tím necháváte otevřená vrátka pro budoucí tepelné čerpadlo bez výměny otopné soustavy (podlahovku do dřevěných trámů netřeba).
- Alternativa k 5 kotlům: jeden centrální zdroj (kaskáda / TČ vzduch-voda ~12 kW) + poměrové měření. Levnější na servis a revize (1 zdroj místo 5), ale složitější právně (SVJ, rozúčtování). Při 5 vlastnících bych zůstal u plánu per-byt.
- Po výměně oken a zateplení dům výrazně utěsníte — větrání je rozebrané v samostatné kapitole níže.

### Porovnání soustav: 5× plynový kotel vs. 5× split (výpočet `vytapeni.py`)

**Výchozí stav: lokální plynová kamna pod okny, žádný kotel, žádné radiátory, žádné rozvody.** To je pro rozhodování klíčové — neexistuje otopná soustava, kterou by bylo škoda opustit. Každá varianta se staví „na zelené louce", takže rozhoduje čistá ekonomika, ne setrvačnost. Plynová varianta A proto **není** levný upgrade stávajícího, ale kompletní nová mokrá soustava (kotel + radiátory + rozvody do každého pokoje + spalinové cesty) — odtud její vysoká investice. Split naopak jen **1:1 nahradí kamna** bodovým zdrojem na stejném místě a využije i stávající prostupy ve zdi (viz níže).

Po zateplení (ztráta ~1,4 kW/byt, topení ~2,2 + TUV ~1,8 MWh/byt·rok) jsme modelem porovnali NPV za 30 let včetně obnovy zařízení (kotle 1× výměna, splity 2×), stálých plateb a servisu. Ceny: plyn 2,6 Kč/kWh, elektřina D57d nízký tarif 4,5 Kč/kWh.

| (celý dům) | A: plyn + radiátory | B: split + el. bojler | B2: split + TČ bojler | C: split + TUV plynem | H: hybrid plyn + split |
|---|---|---|---|---|---|
| Investice | 0,75 mil. Kč | 0,40 mil. Kč | 0,52 mil. Kč | 0,51 mil. Kč | 0,97 mil. Kč |
| Palivo/elektřina | 61 tis. Kč/rok | 60 tis. Kč/rok | 37 tis. Kč/rok | 48 tis. Kč/rok | 47 tis. Kč/rok |
| Stálé platby + servis | 25 tis. Kč/rok | 10 tis. Kč/rok | 10 tis. Kč/rok | 33 tis. Kč/rok | 29 tis. Kč/rok |
| **NPV 30 let** | **2,76 mil. Kč** | **2,23 mil. Kč** | **1,92 mil. Kč** | **2,52 mil. Kč** | **2,94 mil. Kč** |

**Varianta C (topit splitem, vodu ohřívat plynem) nedává smysl:** plynová přípojka každého bytu by nesla jen ~2,9 MWh odběru na TUV, ale stálé platby a revize (~4,5 tis. Kč/byt·rok) zůstávají celé — efektivní cena tepla na TUV tak vyjde ~5,8 Kč/kWh, dráž než obyčejný el. bojler v NT. K tomu zůstává odkouření (vyústění na fasádu je u BD normou omezené, tedy vložkování komína) a investice na úrovni B2. Hlavní úspora elektrických variant je právě ve **zrušení pěti plynových přípojek** — částečné zrušení ji smaže.

**Varianta H (hybrid: plná plynová soustava + menší splity) je nejdražší ze všech.** Motivace je pochopitelná — obava, že TČ bude v mrazech hlučné a „fouká" (odtávací cykly) — takže plyn by nesl tuhé mrazy (~30 % tepla) a TUV, menší ~2,5kW splity zbytek sezóny při COP ~4 + letní chlazení. Provozně to skutečně vychází nejlevněji (47 tis. Kč/rok palivo), jenže se platí **obě investice** (plynová soustava musí stejně pokrýt návrhovou ztrátu, split se jen přidá) a **oboje stálé platby** — 5 přípojek + servis kotlů + servis splitů. Výsledek: o ~0,7 mil. Kč hůř než B, o ~1 mil. hůř než B2, dokonce hůř než čistý plyn. Na obavu z mrazů je levná odpověď už ve variantě B: po zateplení je ztráta bytu ~1,4 kW, split „třídy 25" pojede i při −12 °C na ~50 % výkonu (tiše), a el. panely v ložnicích (15 % tepla v modelu) fungují jako plná bivalentní záloha. Hluk a odtávání si lze ověřit v showroomu, ne koupí druhé otopné soustavy.

**Varianta D (nechat plyn — vyměnit kamna za nová, moderní s uzavřeným spalováním):** nejnižší vstupní investice (~30–60 tis./byt, prostupy zůstávají), ale je to slepá ulička. Plynová kamna neumí kondenzovat (účinnost ~85 %, ne 108 % jako kotel), netopí ekvitermně, neřeší teplou vodu (k tomu zvlášť plynový ohřívač nebo el. bojler) a hlavně **drží pět plynových přípojek se stálými platbami** ~22 tis. Kč/rok za dům jen za to, že přípojka existuje. Po zateplení, kdy spotřeba klesne na minimum, by stálé platby byly větší část účtu než samotný plyn. Žádné chlazení, žádný komfort, a za 15 let se kamna i tak mění. Smysl dává jen jako provizorium s nulovým rozpočtem.

**Split vychází o ~0,53 mil. Kč levněji než plyn (~106 tis. Kč/byt)** a navíc v létě chladí. **TČ bojler místo obyčejného el. bojleru ušetří dalších ~0,3 mil. Kč** — příplatek ~24 tis./byt se vrátí za ~5 let (TUV za COP ~2,2 místo ~1,0). K TČ bojleru prakticky:

- Potřebuje odkud brát vzduch: buď z bytu (chodba/koupelna s objemem ≥ ~20 m³; v zimě teplo bytu doplní split — efektivní COP ~1,8, v létě zadarmo chladí a odvlhčuje — průměr ~2,2 je v modelu), nebo **kanálové provedení s nasáváním/výfukem ven = 2× prostup ⌀160, opět rozhodnout před fasádou**.
- Hluk ~50 dB při ohřevu — neumisťovat na stěnu ložnice; pro 60m² byt volit menší závěsné jednotky (80–120 l, např. typ Nuos/Dražice TC).
- Bonus: provedení s výfukem ven funguje při běhu jako odtahové větrání (vytváří podtlak → čerstvý vzduch štěrbinami). V citlivostní analýze (plyn 2,0–3,8 × elektřina 4,0–6,5 Kč/kWh) vyhrává split ve 13 z 16 scénářů — plyn se vyplatí jen při kombinaci levného plynu (≤ 2,6) a drahé elektřiny (≥ 5,5), tj. bez sazby D57d. Hlavní páka není cena kWh, ale **0,35 mil. Kč ušetřené investice** (žádné radiátory, rozvody, spalinové cesty) a **15 tis. Kč/rok stálých plateb za 5 plynových přípojek**.

K variantě B prakticky:

- **Montáž venkovní jednotky na zateplenou fasádu není problém, ale musí se kotvit do zdiva, ne do polystyrenu.** Plná cihla 45–60 cm malou jednotku (25–45 kg) unese s velkou rezervou; používají se konzoly s přerušeným tepelným mostem (distanční kotvy typu Thermax apod.) nebo se konzola osadí na zdivo před lepením izolace. Ještě jednodušší: **zadní fasáda má balkony — jednotky na balkon**, žádné kotvení do fasády, krátké vedení, snadný servis.
- Kotvy/konzoly a prostupy ⌀65 mm řešit **při zateplování**, stejně jako u rekuperace.
- Kondenzát: v zimě jednotka při topení odtává a kape — svést do okapu/svodu, ne na fasádu souseda.
- Hluk: vybírat jednotky s nočním režimem (~45 dB(A) venku), na balkon na pryžové silentbloky.
- Ložnice se dotápí přes otevřené dveře nebo malým el. panelem (v modelu počítáno 15 % tepla přímotopem).
- **Mrazy:** vybírat jednotky v severském provedení s udávaným topným výkonem při −15 °C (Hyper Heating / Polar / VZ apod.) — drží plný výkon do −15 až −25 °C, ztráta bytu při −12 °C je jen ~1,4 kW, takže i „třída 25“ má velkou rezervu. COP v mrazu klesne na ~2,0–2,3 (stále poloviční cena proti přímotopu); dopad na roční účet je zanedbatelný (~1,7 tis. Kč/dům i v extrémním scénáři). El. panely v ložnicích (1,5–2 kW/byt) slouží zároveň jako plná bivalentní záloha pro případ výpadku jednotky.
- Ověřit kapacitu hlavní elektro přípojky domu (5× split ~1 kW el. + 5× bojler 2 kW — bojlery spínat HDO v noci).
- Sazbu D57d získá byt s TČ — zlevní pak 20 h denně i veškerou ostatní spotřebu bytu (v modelu nezapočteno, další bonus varianty B).

### Elektro — dimenzování přípojky a bytů (výpočet `elektro.py`)

Sanity-check řádu (přesný návrh dělá revizní technik). Po přechodu na all-electric:

| | Příkon |
|---|---|
| Přidané spotřebiče / byt | split ~1,8 kW (mráz) + TČ bojler 0,5 kW kompresor (patrona 2 kW jen nouze) + bivalence 2 kW (zřídka) |
| Zimní **večerní** špička domu | ~20 kW (5× split soudobě 0,85 + vaření domácností; bojlery na HDO mimo) |
| **Noční** špička (HDO dohřev bojlerů) | ~17 kW |
| **Návrhový příkon domu** | **~20 kW + 20 % rezerva ≈ 24 kW** |

- **Hlavní přípojka domu: 3×40 A (27,6 kW) bohatě stačí**, 3×32 A (22 kW) by bylo těsné. Většina BD má 3×50–63 A, takže nejspíš **stávající přípojka vyhoví bez navýšení** — ověřit aktuální hodnotu hlavního jističe a volnou kapacitu.
- **Byt: jistič 3×20–25 A** pokryje split + bojler + varnou desku (patrona bojleru stejně na HDO mimo špičku). Split na vlastní okruh (1f 16 A), bojler na vlastní okruh s HDO stykačem.
- **FVE 4–5 kWp:** střídač ~5 kW, vlastní spotřeba hlavně přes denní ohřev bojlerů; ≤10 kW zdroj = zjednodušená registrace u distributora; sdílení do bytů přes EDC (Lex OZE 2).
- **Klíčové: udělat elektro v jednom tahu** — páteř dimenzovat rovnou na splity + bojlery + FVE (+ chránička na budoucí EV nabíjení), ať se rozvaděč a stoupačky nedělají dvakrát.

## Léto a stínění

Obava z přehřátí je po zateplení z velké části zbytečná: zdivo 45–60 cm zůstane uvnitř obálky jako akumulační hmota, přes den teplo pohltí, v noci se vyvětrá. Rozhodující je slunce okny, ne stěny:

- Trojskla s g = 0,5 odfiltrují polovinu solárních zisků.
- **Venkovní stínění (screeny/žaluzie) na osluněná okna** — schránky a lišty se schovají do ETICS, takže rozhodnout **před realizací fasády**, dodatečná montáž už je vidět a dělá tepelné mosty.
- Noční předchlazení: rekuperační jednotky s letním bypassem, nebo prostě okna v noci.
- Reálné riziko je jen **podkrovní 1kk**: střešní okno s venkovní roletou, šikmina izolovat na U ≤ 0,16 (tloušťka pomáhá i proti letnímu prostupu). Případný malý split pak dává smysl pro podkroví, ne pro celý dům.

## Další náměty a co zařídit (doplněno 2026-06-12)

### Energetika navíc

- **Fotovoltaika na plochou střechu (~4–5 kWp, příp. + šikmina).** Se splity a TČ bojlery je to ideální pár: bojlery fungují jako „baterie“ — přebytky se spínají do ohřevu vody. Výroba ~4,5 MWh/rok, úspora ~15–18 tis. Kč/rok, návratnost ~10–12 let bez dotace. Od Lex OZE 2 lze elektřinu **sdílet mezi byty v domě přes EDC** bez přepojování — jedna FVE na společné střeše obslouží všech 5 bytů. Příprava: chránička ze střechy do rozvaděče už při rekonstrukci elektro.
- **Dotace NZÚ pro bytové domy** — rozhodli jste se bez ní, ale kdyby se to přehodnotilo: kryje zateplení, FVE, rekuperaci i stínění naráz (~30–50 % nákladů) a tento projekt by parametry splnil. Stojí za propočet, jestli administrativa stojí za ~0,3–0,5 mil.
- **Kalibrace modelu fakturami:** než se začne, vytáhněte spotřeby plynu/elektřiny za poslední 2–3 zimy. Srovnání s modelem (42 MWh/rok) odhalí, jestli dům netopí jinak, než předpokládáme — a zpřesní všechny návratnosti. Stejně tak doměřit dům (hloubka, výšky, okna) a přepsat `inputs.py`.

### Technické věci, které se snadno zapomenou

- **Vlhkost a sokl PŘED zateplením.** Přízemí je zapuštěné — pokud zdivo táhne zemní vlhkost, ETICS ji uzavře a problém zhorší. Prověřit (vlhkoměr, mapy solí), případně sanace/drenáž/odkop; sokl řešit XPS perimetrem od základu do ~80 cm nad terén.
- **Předsazená montáž oken** do roviny izolace (purenit/konzoly) — nejlepší tepelný detail, když se mění okna i fasáda naráz. Okna objednávat **až po rozhodnutí tloušťky ETICS**; izolace má překrýt rám o 3–4 cm.
- **Světlá omítka na šedý EPS** (HBW ≥ ~25–30) — tmavé odstíny šedý polystyren v létě přehřívají a systémy je zakazují.
- **Schodiště:** vyměnit i schodišťová okna a vchodové dveře (se samozavíračem) — nevytápěné schodiště se po zateplení fasády „ohřeje“ a přestane chladit byty.
- **Zhlaví dřevěných trámů:** při otevřených podlahách zkontrolovat konce stropních trámů ve fasádních stěnách (hniloba). Po vnějším zateplení budou v teple a suchu — ale opravit se musí před tím.
- **Kontrola kvality díla:** termokamera před (najde skryté vady) i po (převzetí díla), volitelně blower-door test. Pár tisíc, které disciplinují zhotovitele.

### Koordinace, až bude lešení

- **Hromosvod** — nové kotvení přes izolaci + revize (povinná).
- **Klempířina** — parapety a oplechování na novou tloušťku stěny; okapy, svody.
- **Kabely na fasádě** (zvonky, osvětlení, internet, anténa) — přeložit do chrániček pod izolaci.
- **Balkony** — statika a kotvení zábradlí vyřešit před ETICS; balkonová deska je tepelný most (zvážit izolaci z obou stran desky).
- **Stoupačky** — když se kvůli vytápění/bojlerům bourá, udělat naráz vodu, kanalizaci a elektro; posílení přípojky kvůli TČ + bojlerům, případně chránička na budoucí EV nabíjení do dvora.

### Využití stávajících prostupů (díry po plynových topidlech pod okny)

Dům měl plynová topidla pod okny v každé místnosti — po odkouření zůstává **prostup skrz fasádu ⌀~100–130 mm pod každým oknem, ~30 cm nad podlahou.** To je z hlediska polohy ideální dispozice (otvor v každé obytné místnosti) a vyplatí se ji využít:

- **Rekuperace (⌀160 mm): velmi dobré využití.** Dřív jsem polohu uváděl jako problém — tady odpadá, protože díra je přímo v každém pokoji, kam přívod čerstvého vzduchu patří. Stačí prostup rozvrtat z ~120 na 160 mm (stará díra poslouží jako vodítko). **Pozice pod oknem je pro větrání klasická** (jako kdysi topidlo/radiátor — kryje studený sálavý pád od skla); vzduch z rekuperace je předehřátý na ~17 °C, takže ani nízko u podlahy netáhne. Jeden ⌀160 prostup = jedna kyvná (push-pull) jednotka na místnost → čistá decentrální rekuperace pokoj po pokoji, jednotka sedí tam, kde bylo topidlo. Vybrat model pro nízkou/parapetní montáž.
- **Split (chladivo ⌀65 mm): využitelné, sedí na parapetní jednotku.** Nízká díra (30 cm) neodpovídá běžnému nástěnnému splitu u stropu, ale **přesně sedí na podlahový/parapetní split** („console“), který se montuje nízko pod okno jako radiátor — chladivo, kondenzát i kabel projdou původním (širším) otvorem a ven má rovnou spád. Pokud byste chtěl klasický split vysoko, vede se trubka v liště dolů k díře (méně elegantní) nebo se vrtá nová díra nahoře.
- **TČ bojler (kanálový, 2× ⌀160 mm):** méně relevantní — bojler bývá v koupelně/technické, ne pod oknem pokoje; tam použít vlastní vrty.
- **Vždy:** ověřit, že díra ústí čistě i z **venkovní** strany (po zateplení bude v rovině ETICS — utěsnit proti tepelnému mostu a kondenzaci), zkontrolovat, že v okolí ve zdi nezůstal starý plynový rozvod (odpojit/zaslepit), a rozhodnout **před nalepením izolace**. Co se nevyužije, vyplnit zděnou/minerální zátkou (ne pěnou skrz celou tloušťku — požár a tepelný most).

> **Doporučení:** tahle dispozice (otvor v každém pokoji pod oknem) přímo vybízí ke **kombinaci parapetní split + decentrální rekuperace v každé místnosti** — obojí se schová pod parapet tam, kde dřív viselo topidlo, a využije stávající prostup. Stojí za to nechat projektanta rozkreslit, které otvory na co, ještě **před** výměnou oken (kvůli štěrbinám) a fasádou.

### Papíry a organizace

- **Projekt + požárně bezpečnostní řešení (PBŘ)** — ETICS na bytovém domě ho vyžaduje; potvrdí i náš předpoklad požární výšky < 12 m (EPS ano/ne).
- **Ohlášení/stavební povolení** na zateplení a změnu vytápění; u přestavby podkroví na 1kk změna užívání.
- **Hluk TČ:** noční limit 40 dB u chráněné fasády souseda — vybrat tiché jednotky a doložit (výrobci mají kalkulačky); ušetří to spory.
- **Právní rámec 5 vlastníků:** SVJ / spoluvlastnická dohoda, fond oprav, úvěr pro SVJ (banky na zateplení půjčují proti fondu oprav za slušné sazby).
- **Komíny:** při variantě B2 nechat komíny formálně vyřadit z provozu (ukončí povinné revize) — ale nebourat, hodí se jako trasa pro chráničky/odvětrání.

## Jak výpočet vznikl

Měsíční bilanční metoda dle **ČSN EN ISO 13790** (princip zjednodušeného PENB): ztráty prostupem po konstrukcích + větrání (n = 0,45 h⁻¹), proti tomu vnitřní zisky 4 W/m² a solární zisky okny dle orientace, s faktorem využitelnosti zisků. Podkroví jako nevytápěný prostor přes činitel b (ISO 13789). Ekonomika: minimalizace *investice + diskontované náklady na plyn za 30 let* (diskont 3 %, reálná eskalace plynu 1 %) na mřížce tlouštěk fasáda × střecha × šikmina.

**Není to oficiální PENB** — ten smí vystavit jen energetický specialista a počítá i TUV, osvětlení a porovnání s referenční budovou. Pro rozhodnutí „jak tlustě zateplit“ je ale tento model přesnější než PENB, protože optimalizuje skutečné náklady.

### Klíčové předpoklady (ODHADY k doměření — vše v `inputs.py`)

- Hloubka domu / plocha podkroví 15 m², orientace fasád V/Z, světlá výška 2,9 m.
- Stávající okna U = 2,8; plochá střecha U = 1,0; podlaha přízemí U = 0,9 (b = 0,45) — podlahu jsem neoptimalizoval (dřevěné trámy, zásah složitý; případné 4–6 cm při výměně podlah dolního bytu pomůže).
- λ zdiva 0,80 W/mK (plná cihla), šedý EPS 0,032, MW 0,036.
- Ceny: ETICS šedý EPS 1 400 Kč/m² fix + 25 Kč/m²·cm; plochá střecha 900 + 30; PUR 60 + 27; plyn 2,6 Kč/kWh (citlivost 2,0–3,5 v grafu).

### Spuštění

```
python3 optimize.py   # tabulky do konzole, grafy do ./vystupy/
```

Po doměření stačí upravit `inputs.py` a pustit znovu.

## Zdroje cen

- [kolikmaterialu.cz — Kolik stojí zateplení domu 2026](https://kolikmaterialu.cz/kolik-stoji-zatepleni-domu/), [zateplení fasády](https://kolikmaterialu.cz/kolik-stoji-fasada/)
- [Stavby Čiperka — Ceny materiálu na zateplení 2026](https://stavbyciperka.cz/blog/cena-materialu-na-zatepleni-v-roce-2026-velky-prehled-a-srovnani/)
- [CenaZateplení.cz — šedý EPS](https://cenazatepleni.cz/zatepleni-fasady-sedym-polystyrenem-eps-f-cena-prace-materialu/), [plochá střecha](https://cenazatepleni.cz/zatepleni-ploche-strechy-cena-materialu-a-prace/), [stříkaná izolace](https://cenazatepleni.cz/zatepleni-strechy-strikanou-izolaci-cena-za-m2/)
- [Elektřina.cz — cena plynu za kWh 2026](https://www.elektrina.cz/cena-plynu-za-kwh), [TZB-info — přehled cen plynu](https://www.tzb-info.cz/ceny-paliv-a-energii/13-prehled-cen-zemniho-plynu), [Veleton — cena 1 kWh tepla 2026](https://www.veleton.cz/2025/kolik-zaplatite-za-1kwh-tepla-v-2026)
