# Rešerše literatury

Agent pro orientační rešerše, mapující přehledy a podklady pro systematické přehledy napříč obory. Výstupy píše ve výchozím nastavení česky a používá APA 7.

## Spuštění v Codexu

Otevři repozitář v Codexu a zadej například tento požadavek.

> Použij $reserse-literatury. Proveď mapující přehled k tématu [výzkumná otázka]. Uveď vyhledávací metodu, přehled poznatků, omezení a bibliografii. Výstup ulož do reports/ a nahraj na připojený GitHub.

V Codex CLI lze stejný postup spustit z kořene repozitáře.

```bash
codex --search exec --sandbox workspace-write 'Použij $reserse-literatury. Připrav mapující přehled k tématu [výzkumná otázka] a ulož výsledek do reports/.'
```

[Specifikace dovednosti](.agents/skills/reserse-literatury/SKILL.md) obsahuje celý systémový prompt. V nastavení Codexu s vlastními agenty je dostupný také agent [literature_researcher](.codex/agents/literature_researcher.toml). Lze ho výslovně povolat v zadání hlavnímu agentovi.

## Přístup ke zdrojům

Agent používá nástroje dostupné v dané relaci Codexu. Pro samostatné dohledání bibliografických záznamů v Crossref je k dispozici tento příkaz. Vyžaduje Python 3 a HTTPS přístup k `api.crossref.org`.

```bash
python3 tools/crossref.py "urban heat mitigation systematic review" --rows 10
```

Příkaz vrací JSON s provedeným dotazem, datem, počtem skutečně vrácených záznamů a jejich metadaty. Údaje z Crossref slouží k dohledávání literatury a ověřování citací. Pro vyhodnocení výsledků studie použij dostupný plný text nebo označený abstrakt. Bez přístupu k odborným zdrojům může agent zpracovat dodaná PDF, abstrakty nebo exporty. Pokud žádné podklady nemá, připraví strategii hledání a označí, které dotazy ještě nebyly provedeny.

## Výstupy a ověření

Hotové rešerše patří do [reports/](reports/). Nahraj na GitHub jen výstup a materiály určené ke sdílení. Klíče, důvěrné podklady a kopie plných textů ponech mimo repozitář.

```bash
python3 -m unittest discover -s tests
```
