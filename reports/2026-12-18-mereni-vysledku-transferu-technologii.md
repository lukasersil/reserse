# Jak univerzity měří výsledky transferu technologií

*Předběžná orientační rešerše a návrh ukazatelů. Stav k 18. prosinci 2026.*

## Stručná odpověď

Univerzitní kanceláře transferu technologií běžně evidují oznámené vynálezy, patentové přihlášky, uzavřené licence a opce, příjmy z licencí a vznik spin-offů. Tyto ukazatele popisují, kolik projektů kancelář zpracovala a k jakým obchodním výsledkům dospěla. Při hodnocení přínosu je potřeba sledovat také další osud technologií. U licence lze zjišťovat, zda partner splnil vývojové milníky a řešení nasadil. U spin-offu lze sledovat jeho pokračující činnost a využití technologie. U veřejného nebo otevřeného transferu má význam doložené převzetí metodiky, softwaru či postupu.

Pro vedení univerzity doporučuji kombinovat roční přehled aktivit s výsledky skupin případů zahájených ve stejném období a s doloženými příklady dopadů. Díky tomu lze rozlišit objem práce, uskutečněný transfer a změny, které nastaly po využití technologie.

## Otázka, rozsah a stav ověření

**Otázka.** Jaké ukazatele používají univerzity a systémy národního vykazování pro měření transferu technologií, co jednotlivé ukazatele zachycují a podle jakých pravidel je lze porovnávat?

Transfer technologií zde zahrnuje předávání výsledků výzkumu k využití prostřednictvím licencí, spin-offů, společného vývoje a doloženého nekomerčního nasazení. Širší výměnu znalostí zahrnuji tam, kde pomáhá vysvětlit, jak lze zachytit transfer mimo licenční smlouvy. Přehled se soustředí na zkušenosti ze Severní Ameriky, Spojeného království a evropských či mezinárodních metodik.

**Provedené kroky.** Z cloudového prostředí jsem zkusil otevřít zdroje AUTM, HESA, KEF, OECD, publikační repozitář JRC a provést dotaz v Crossref. Přístup k těmto službám zastavil síťový proxy server kódem HTTP 403. Pokus použít živé vyhledávání z Codex CLI také skončil síťovou chybou. Pokusy neposkytly záznamy vhodné k posouzení. Bibliografie níže uvádí výchozí odborné práce a rámce. Jejich plné texty, záznamy DOI a aktuální metodiky se v tomto běhu nepodařilo otevřít. Text proto neuvádí aktuální souhrnné počty, pořadí institucí ani závěry založené na nově extrahovaných datech. Doporučené metriky a časové horizonty označuji jako návrh, který lze přizpůsobit místním podmínkám.

Pokus o vyhledávání v Crossref z 18. prosince 2026 lze zopakovat tímto příkazem.

```bash
python3 tools/crossref.py "university technology transfer performance indicators licensing spin-off" --rows 10
```

## Co zachycují běžné ukazatele

| Úroveň | Typické ukazatele | Co ukazují | Na co dát pozor |
|---|---|---|---|
| Vstupy | Výdaje na výzkum, úvazky kanceláře transferu, finance na ověření konceptu | Rozsah výzkumné základny a kapacitu pro transfer | Výdaje i úvazky mají v různých institucích odlišný rozsah. Pro srovnání je třeba sjednotit definice. |
| Práce s případy | Oznámené vynálezy, posouzené případy, granty na ověření konceptu, čas k prvnímu rozhodnutí | Příliv projektů a průběh jejich zpracování | Aktivní interní propagace může zvýšit počty oznámení, aniž se hned změní využití výsledků. |
| Ochrana duševního vlastnictví | Nové prioritní přihlášky, patentové rodiny, udělené patenty | Rozsah a podobu ochrany zvolených výsledků | Jedna patentová rodina může obsahovat více národních podání. Patentová ochrana sama nedokládá nasazení technologie. |
| Dohody o transferu | Nové licence, opce, aktivní licenční smlouvy, dohody o společném vývoji | Právní a obchodní kroky k využití výsledků | Opce a licence vytvářejí různá oprávnění. Jedna smlouva může pokrýt několik technologií a jedna technologie může mít více licencí. |
| Podnikání a příjmy | Nové spin-offy, přežití spin-offů, příjmy z licencí, navazující investice | Vznik podniků, finanční návratnost a schopnost získat kapitál | Příjmy v jednotlivém roce může výrazně ovlivnit jedna transakce. Investice do spin-offu a licenční příjem univerzity patří do různých kategorií. |
| Využití a dopady | Technologie v provozu, nové produkty či služby, externí převzetí otevřených řešení, doložené přínosy pro uživatele | Praktické využití výsledků a jeho následky | Je třeba zachytit časový odstup, původ dokladu a podíl univerzity i partnerů na výsledku. |

Toto členění spojuje přístup zaměřený na výsledky a produktivitu kanceláří transferu s širším pojetím účinnosti transferu. Literatura o spolupráci univerzit s praxí rozlišuje komercializaci duševního vlastnictví a další formy jako smluvní výzkum, poradenství a výzkumnou spolupráci. Při porovnávání je potřeba vědět, zda vykazované číslo zahrnuje jen komercializaci, nebo i další formy využití výsledků (Bozeman, 2000; Perkmann et al., 2013; Siegel et al., 2003).

## Co lze převzít z používaných rámců

| Rámec nebo zdroj | Zaměření | Využití pro univerzitní hodnocení |
|---|---|---|
| **AUTM Licensing Activity Survey** | Vynálezy, patenty, licence a opce, licenční příjmy a vznik startupů ve vykazujících institucích | Dobré východisko pro slovník provozních a komercializačních ukazatelů. U srovnání použij definice a jednotky konkrétního ročníku. |
| **Britský HE-BCI Survey** | Interakce vysokoškolských institucí s podniky a komunitou. Zahrnuje výzkumné a poradenské aktivity, duševní vlastnictví i spin-offy. | Umožňuje oddělit příjmy z různých typů aktivit a sledovat širší vztahy univerzit s praxí. Výsledky nelze bez úprav přímo srovnat se samotným licenčním šetřením. |
| **Knowledge Exchange Framework v Anglii** | Širší výměna znalostí. Samostatně zobrazuje duševní vlastnictví a komercializaci i další oblasti, například spolupráci s podniky či místní rozvoj. | Užitečný příklad vícerozměrného pohledu a práce se skupinami institucí s podobnými charakteristikami. |
| **Evropská práce JRC o metrikách transferu znalostí** | Harmonizace ukazatelů a jejich definic | Východisko pro společný slovník, má-li stejný ukazatel vykazovat více institucí nebo účastníků programu. |
| **OECD k univerzitně-podnikové spolupráci** | Více cest, jimiž znalosti přecházejí mezi výzkumem a podniky, a odpovídající politiky | Pomáhá rozlišit licencování, společný výzkum a další formy interakce, které mohou vést k využití výsledků. |
| **Případové studie dopadu v REF** | Strukturovaný popis přínosu výzkumu mimo akademickou sféru | Vzor pro dokládání řetězce od výzkumu k využití a dopadu. Užitečné doplnění počtů smluv a příjmů. |

## Jak ukazatele navrhnout pro konkrétní univerzitu

### Počítej případy i smlouvy

Jednomu případu přiřaď identifikátor a propoj s ním související oznámení, patentové rodiny, dohody, spin-offy i důkazy využití. Pak lze samostatně vykázat například počet nových licencí a počet unikátních technologií s licencí. U spoluvlastnictví předem určete, zda se vykazuje každý případ v každé zapojené instituci, nebo se pro souhrn započítá pouze jednou.

### Rozlišuj roční výkon a dlouhodobý výsledek

Licence uzavřené letos často vycházejí z vynálezů oznámených v předchozích letech. Pro vyhodnocení průchodu transferem je vhodnější sledovat případy podle roku vstupu. Například **podíl případů s licencí do tří let** vypočti jako počet unikátních způsobilých případů z daného roku, které získaly první licenci do tří let, dělený všemi způsobilými případy z téhož roku s dokončeným tříletým pozorováním. Vymezení způsobilosti stanov předem. Změnu metodiky zaznamenej a u novějších neuzavřených období uveď rozpracovanost samostatně. Tři roky jsou příklad, vhodný horizont závisí na oboru.

### Měř využití licencí i dalších cest transferu

Pro licenci zaveď jednoduché stavy, například „podepsaná“, „vývoj u partnera“, „ověřený pilot“, „nasazená“ a „ukončená“. Míru využití uváděj spolu s podílem případů, u kterých se podařilo zjistit stav. Při nízkém pokrytí rozliš potvrzené nasazení, doložené nenasazení a neznámý stav. Stejné pravidlo můžeš použít u přežití spin-offů nebo převzetí otevřených výsledků.

### Pracuj s rozdíly mezi institucemi

Vykazuj absolutní počty i vhodnou míru, například počet oznámení vynálezů na objem výdajů na výzkum. Uveď rok, měnu, rozsah zahrnutých výdajů a definici čitatele. Srovnávej univerzity se srovnatelným oborovým zaměřením a evidencí. U příjmů ukaž víceletý trend a míru koncentrace do největších projektů, pokud to dovolují pravidla zveřejňování.

### Doplň případové studie dopadu

U vybraných případů eviduj, jaký výsledek univerzita vytvořila, jak se dostal k uživatelům, kdo jej převzal, co se změnilo a jak to lze doložit. Jako podklady poslouží doklad o uvedení produktu na trh, dokumentované nasazení u partnera, veřejná metodika nebo měření před změnou a po ní. Samostatně popiš přínos univerzity, partnerů a dalších vlivů. Jednotlivé případy vybírej podle předem popsaných pravidel, pokud mají vypovídat o celém portfoliu.

## Doporučená základní sada

| Co vykazovat | Jak a odkud |
|---|---|
| Nové případy podle oborů a typů výsledku | Počet unikátních případů za rok z interní evidence. |
| Čas do rozhodnutí o dalším postupu | Medián počtu dní od oznámení do rozhodnutí. Spolu s ním zveřejni počet dosud nerozhodnutých případů. |
| Nové licence a opce | Samostatné počty smluv a počet unikátních technologií, kterých se týkají. Zdroj tvoří smluvní evidence. |
| Využití technologií | Počet případů s doloženým pilotem a s doloženým nasazením. Uveď posuzovanou skupinu a počty případů s neznámým stavem. |
| Nové a nadále aktivní spin-offy | Počet založených spin-offů v daném roce a stav po zvoleném období. Ověř v rejstříku nebo u firmy podle místní definice aktivity. |
| Licenční příjmy | Roční příjem v definovaném účetním rozsahu. Uveď, jak zacházíš s refundací patentových nákladů, prodejem podílů, mimořádnými platbami a čistými příjmy. |
| Doložené využití bez licence | Eviduj například převzetí otevřeného softwaru nebo metodiky externím uživatelem. Uváděj typ využití a zdroj dokladu. |
| Příklady doloženého dopadu | Ke každému případu uveď konkrétní změnu, období, podklady a příspěvek univerzity. |

V českém vysokoškolském prostředí lze sadu použít pro interní hodnocení kanceláře transferu a jednotlivých fakult. Před mezivysokoškolským srovnáním je vhodné sjednotit zejména definici spin-offu, skupiny patentů, ročního příjmu a skutečně využívané technologie. Tento přehled neověřoval aktuální české vykazovací předpisy nebo metodiky jednotlivých škol.

## Výchozí literatura a metodiky k ověření

V této relaci se nepodařilo ověřit úplné záznamy ani otevřít jednotlivé dokumenty. Odkazy slouží k následné kontrole.

- AUTM. (bez data). *Licensing Activity Survey*. Výchozí zdroj pro licenční a komercializační ukazatele. [AUTM](https://autm.net/)
- Bozeman, B. (2000). Technology transfer and public policy: A review of research and theory. *Research Policy, 29*(4–5), 627–655. [DOI](https://doi.org/10.1016/S0048-7333(99)00093-1)
- Campbell, A., Cavalade, C., Haunold, C., Karanikic, P., & Piccaluga, A. (2020). *Knowledge transfer metrics: Towards a European-wide set of harmonised indicators*. Publications Office of the European Union. [JRC Publications Repository](https://publications.jrc.ec.europa.eu/)
- Higher Education Statistics Agency. (bez data). *Higher Education Business and Community Interaction (HE-BCI)*. [Business and community data](https://www.hesa.ac.uk/data-and-analysis/business-community)
- OECD. (2019). *University–industry collaboration: New evidence and policy options*. OECD Publishing. [DOI](https://doi.org/10.1787/e9c1e648-en)
- Perkmann, M., Tartari, V., McKelvey, M., Autio, E., Broström, A., D’Este, P., Fini, R., Geuna, A., Grimaldi, R., Hughes, A., Krabel, S., Kitson, M., Llerena, P., Lissoni, F., Salter, A., & Sobrero, M. (2013). Academic engagement and commercialisation: A review of the literature on university–industry relations. *Research Policy, 42*(2), 423–442. [DOI](https://doi.org/10.1016/j.respol.2012.09.007)
- Research England. (bez data). *Knowledge Exchange Framework*. [KEF](https://kef.ac.uk/)
- Research Excellence Framework. (2021). *REF 2021 results*. Databáze výsledků a případových studií dopadu. [REF 2021](https://results2021.ref.ac.uk/)
- Siegel, D. S., Waldman, D., & Link, A. (2003). Assessing the impact of organizational practices on the relative productivity of university technology transfer offices: An exploratory study. *Research Policy, 32*(1), 27–48. [DOI](https://doi.org/10.1016/S0048-7333(01)00196-2)
- Thursby, J. G., & Kemp, S. (2002). Growth and productive efficiency of university intellectual property licensing. *Research Policy, 31*(1), 109–124. [DOI](https://doi.org/10.1016/S0048-7333(00)00160-8)

## Vyhledávací strategie pro navazující ověření

**Kritéria výběru.** Zahrnout recenzované studie, institucionální metodiky a technické příručky, které popisují konkrétní ukazatel transferu technologií nebo znalostí u vysokoškolských institucí a ukazují, jak se počítá, používá nebo interpretuje. Vyřadit obecné žebříčky podnikavosti a metriky výzkumného výkonu, u kterých chybí vazba na transfer nebo využití znalostí. Publikační období při prvním hledání neomezovat. Případná omezení jazyků nebo období uvést.

**Navržené dotazy, které se nepodařilo provést.** Přizpůsobit zvlášť pro databázi, vyhledávač a institucionální web.

```text
("university technology transfer" OR "academic technology transfer"
 OR "university knowledge exchange")
AND (indicator* OR metric* OR "performance measurement" OR benchmarking)

("technology transfer office*" OR "university licensing"
 OR "academic spin-off*" OR "university spinout*")
AND (outcome* OR adoption OR commerciali?ation OR impact)

("transfer technologií" OR "transfer znalostí")
AND (univerzit* OR "vysoké školy")
AND (indikátor* OR ukazatel* OR metrik* OR hodnocení)
```

U každého ověřeného zdroje zachytit instituci, jurisdikci, období, definici ukazatele, jednotku, případný jmenovatel, zdroj dat a pravidlo pro přiřazení výsledku. U praktického využití a dopadu zapsat délku sledování a druh důkazu. Teprve po kontrole primárních metodik přidat konkrétní názvy položek a srovnání jejich definic.
