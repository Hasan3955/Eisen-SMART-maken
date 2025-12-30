---
title: SMART Requirement Editor
emoji: 🎯
colorFrom: blue
colorTo: purple
sdk: gradio
app_file: app.py
pinned: false
---

# 🎯 SMART Requirement Editor

Python tool die eisteksten verbetert volgens SRS (Systems Requirements) en ARS (Administrative Requirements) standaarden. Converteert gewone tekst naar SMART-formatted vereisten met automatische classificatie.

## ✨ Features

- **Excel-ondersteuning**: Lees en schrijf Excel-bestanden (.xlsx)
- **Automatische classificatie**: Herkent Functionele, Raakvlak, Aspect, Ontwerp en Procesvereisten
- **SMART-verbetering**: Herschrijft eisteksten met SMART-prestaties (Specific, Measurable, Achievable, Relevant, Time-bound)
- **Titel generatie**: Genereert automatisch korte titels voor elke eis
- **OpenAI integratie**: AI-verbetering voor betere resultaten
- **Web Interface**: Gebruiksvriendelijke Gradio interface voor niet-technische gebruikers

## 🚀 Online Gebruiken (Aanbevolen)

**Gebruik de web interface op Hugging Face Spaces:**
- Geen installatie nodig
- Werkt in je browser
- Makkelijk te delen met collega's
- Automatische updates

👉 **[Klik hier om de app te gebruiken](https://huggingface.co/spaces/YOUR_USERNAME/smart-requirement-editor)** (na deployment)

## 📦 Lokale Installatie

### Vereisten

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### Command Line Gebruik

```bash
# Verwerk Excel-bestand
python cli.py --input eisen.xlsx --output eisen_verbeterd.xlsx --use-openai

# Met specifieke kolomnaam
python cli.py --input eisen.xlsx --output eisen_verbeterd.xlsx --column "Eistekst" --use-openai
```

### Web Interface (Lokaal)

```bash
python app.py
```

Open dan je browser op `http://localhost:7860`

## 📖 Gebruik

**📖 Zie [GEBRUIK.md](GEBRUIK.md) voor een uitgebreide gebruikershandleiding met voorbeelden!**

### Basis gebruik:

1. Upload je Excel-bestand met eisteksten
2. (Optioneel) Geef de kolomnaam op met eisteksten
3. Klik op "Verwerk Bestand"
4. Download het verbeterde Excel-bestand

## 📊 Output

Het output Excel-bestand bevat **alle originele kolommen uit je input-bestand** plus drie nieuwe kolommen:

- ✅ **Originele kolommen**: Alle originele data blijft volledig behouden (inclusief de originele eistekst)
- **Titel**: Korte titel voor elke eis (max 10 woorden)
- **Verbeterde Tekst**: Eistekst herschreven volgens SRS/ARS formaten met SMART-prestaties
- **Type**: Geclassificeerd type (functioneel, raakvlak, aspect, ontwerp, proces_werkzaamheden, proces_deliverables)

## 📋 SRS/ARS Formaten

Het systeem herschrijft eisteksten volgens de volgende formaten:

### SRS (Systems Requirements):
1. **Functionele Eisen**: `<systeem> zal <functioneren> met <SMART-prestaties>`
2. **Raakvlak Eisen**: `<systeem> moet <raakvlak> naar/van <ander systeem> met <SMART-prestaties>`
3. **Aspect Eisen**: `<systeem> zorgt/faciliteert <aspect> met <SMART prestatie>`
4. **Ontwerp Eisen**: `<systeem> zal passen / zal zijn <grens / voorgeschreven oplossing>`

### ARS (Administrative Requirements):
1. **Procesvereiste (Werkzaamheden)**: `<organisatie> zal <activiteit uitvoeren> met / op <SMART beschrijving kwaliteit / planning>`
2. **Procesvereiste (Deliverables)**: `<product> bevat / is <SMART-beschrijving inhoud / kwaliteit>`

## 🔧 Deployment naar Hugging Face Spaces

### Stap 1: GitHub Repository

1. Maak een nieuwe repository op GitHub
2. Push deze code naar GitHub:

```bash
git init
git add .
git commit -m "Initial commit: SMART Requirement Editor"
git remote add origin https://github.com/YOUR_USERNAME/smart-requirement-editor.git
git push -u origin main
```

### Stap 2: Hugging Face Spaces

1. Ga naar [Hugging Face Spaces](https://huggingface.co/spaces)
2. Klik op "Create new Space"
3. Kies:
   - **Space name**: `smart-requirement-editor`
   - **SDK**: `Gradio`
   - **Visibility**: Public (of Private)
4. Klik "Create Space"
5. In de "Files" tab, upload of commit:
   - `app.py`
   - `smart_agent.py`
   - `cli.py`
   - `requirements.txt`
   - `README.md`
6. Voeg je OpenAI API key toe als Secret:
   - Ga naar Settings → Secrets
   - Voeg toe: `OPENAI_API_KEY` met je API key waarde
7. De app wordt automatisch gebouwd en gedeployed!

### Automatische Updates

- Elke keer dat je code naar GitHub pusht, kun je de HF Space verbinden met GitHub
- Ga naar Settings → Repository
- Verbind je GitHub repository
- Elke push triggert automatisch een rebuild

## 📝 Project Structuur

```
.
├── app.py                 # Gradio web interface
├── cli.py                 # Command line interface
├── smart_agent.py         # Hoofdlogica voor eistekst verbetering
├── requirements.txt       # Python dependencies
├── README.md             # Dit bestand
├── GEBRUIK.md           # Gebruikershandleiding
└── .gitignore           # Git ignore bestand
```

## 🔒 Privacy & Security

- **API Key**: De OpenAI API key is ingesteld in de code voor lokale ontwikkeling
- **Voor Production**: Gebruik environment variables of Hugging Face Secrets
- **Data**: Geüploade Excel-bestanden worden tijdelijk opgeslagen en automatisch verwijderd na verwerking

## 📄 Licentie

Dit project is beschikbaar voor gebruik binnen je organisatie.

## 🤝 Contributie

Voor vragen of verbeteringen, maak een issue of pull request op GitHub.

## 📧 Contact

Voor vragen over het gebruik, zie [GEBRUIK.md](GEBRUIK.md).
