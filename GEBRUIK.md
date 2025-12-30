# Gebruikshandleiding - SMART Requirement Editor

## Snel starten

### Stap 1: Installeer de benodigde pakketten

```bash
# Als 'pip' niet in je PATH zit, gebruik de module-vorm:
python -m pip install -r requirements.txt

# Of: activeer eerst de virtuele omgeving (Windows PowerShell) en installeer daarna:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Alternatief op Windows als 'python' niet werkt:
py -m pip install -r requirements.txt
```

### Stap 2: Bereid je Excel-bestand voor

Zorg dat je Excel-bestand (.xlsx) een kolom heeft met eisteksten. Bijvoorbeeld:

| Eistekst |
|----------|
| Het systeem moet gebruikers kunnen authenticeren |
| Het systeem moet data uitwisselen met het CRM systeem |
| Het systeem moet 99.9% beschikbaarheid hebben |

### Stap 3: Voer het script uit

**Basis gebruik:**
```bash
python cli.py --input test_eisen.xlsx --output verbeterde_eisen.xlsx --use-openai
```

**Met specifieke kolomnaam:**
```bash
python cli.py --input test_eisen.xlsx --output verbeterde_eisen.xlsx --use-openai --column "Eistekst"
```

**Met specifiek werkblad:**
```bash
python cli.py --input test_eisen.xlsx --output verbeterde_eisen.xlsx --use-openai --column "Eistekst" --sheet "Eisen"
```

## Wat gebeurt er?

1. Het script leest je Excel-bestand
2. Het vindt de kolom met eisteksten (automatisch of via `--column`)
3. Voor elke eistekst:
   - Genereert een korte titel
   - Classificeert het type (Functioneel, Raakvlak, Aspect, Ontwerp, Proces)
   - Herschrijft de tekst volgens SRS/ARS standaarden met SMART-prestaties
4. Slaat alles op in een nieuw Excel-bestand

## Output Excel-bestand

Het output Excel-bestand bevat **alle originele kolommen** plus drie nieuwe kolommen:

- **Originele kolommen**: Alle data uit je input-bestand blijft behouden
- **Titel**: Korte titel voor elke eis (max 10 woorden)
- **Verbeterde Tekst**: Eistekst herschreven volgens SRS/ARS formaten met SMART-prestaties
- **Type**: Geclassificeerd type (functioneel, raakvlak, aspect, ontwerp, proces_werkzaamheden, proces_deliverables)

### Voorbeeld output:

| Eistekst | Titel | Verbeterde Tekst | Type |
|----------|-------|------------------|------|
| Het systeem moet gebruikers kunnen authenticeren | Gebruikersauthenticatie functionaliteit | Het systeem zal gebruikers authentiseren met een succespercentage van 95% binnen 2 seconden... | functioneel |
| Het systeem moet data uitwisselen met het CRM systeem | Data-uitwisseling met CRM systeem | Het systeem moet data uitwisselen met het CRM systeem met een nauwkeurigheid van 99%... | raakvlak |

## Command-line opties

### Verplichte opties:
- `--input` of `-i`: Pad naar je input Excel-bestand
- `--output` of `-o`: Pad waar het output Excel-bestand wordt opgeslagen

### Optionele opties:
- `--use-openai`: Gebruik OpenAI voor betere resultaten (aanbevolen)
- `--column` of `-c`: Naam van de kolom met eisteksten (als niet opgegeven, wordt automatisch de eerste tekstkolom gebruikt)
- `--sheet` of `-s`: Naam van het werkblad (als niet opgegeven, wordt het eerste werkblad gebruikt)
- `--title-column`: Naam voor de titelkolom (standaard: "Titel")
- `--improved-column`: Naam voor de verbeterde tekstkolom (standaard: "Verbeterde Tekst")
- `--type-column`: Naam voor de typekolom (standaard: "Type")

## Voorbeelden

### Voorbeeld 1: Eenvoudig gebruik
```bash
python cli.py --input eisen.xlsx --output eisen_verbeterd.xlsx --use-openai
```

### Voorbeeld 2: Met specifieke kolom
```bash
python cli.py --input eisen.xlsx --output eisen_verbeterd.xlsx --use-openai --column "Requirement Text"
```

### Voorbeeld 3: Met specifiek werkblad
```bash
python cli.py --input eisen.xlsx --output eisen_verbeterd.xlsx --use-openai --column "Eistekst" --sheet "Requirements"
```

### Voorbeeld 4: Aangepaste kolomnamen
```bash
python cli.py --input eisen.xlsx --output eisen_verbeterd.xlsx --use-openai --title-column "Korte Titel" --improved-column "SMART Eis" --type-column "Categorie"
```

## Tips

1. **Backup maken**: Maak altijd een backup van je originele Excel-bestand voordat je het verwerkt
2. **Test eerst**: Test eerst met een klein Excel-bestand om te zien of alles werkt zoals verwacht
3. **Kolomnamen**: Zorg dat de kolomnaam met eisteksten duidelijk is (bijv. "Eistekst", "Requirement", "Text")
4. **OpenAI**: Gebruik `--use-openai` voor de beste resultaten (de API key is al ingesteld in de code)

## Problemen oplossen

**Fout: "Kolom niet gevonden"**
- Controleer of de kolomnaam exact overeenkomt (hoofdletters/kleine letters)
- Gebruik `--column` om de juiste kolom aan te geven

**Fout: "Geen tekstkolom gevonden"**
- Zorg dat er minstens één kolom met tekst is in je Excel-bestand
- Controleer of het bestand correct is opgeslagen als .xlsx

**Geen verbeteringen**
- Zorg dat je `--use-openai` gebruikt voor AI-verbeteringen
- Zonder deze flag gebruikt het systeem alleen heuristische verbeteringen

## Ondersteuning

Voor vragen of problemen, controleer de README.md voor meer technische details.

