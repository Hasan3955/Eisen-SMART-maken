# 🚀 Deployment naar Hugging Face Spaces

## Snelle Start

### Stap 1: GitHub Repository Maken

1. Maak een nieuwe repository op GitHub (bijv. `smart-requirement-editor`)
2. Push deze code:

```bash
git init
git add .
git commit -m "Initial commit: SMART Requirement Editor"
git remote add origin https://github.com/JOUW_USERNAME/smart-requirement-editor.git
git push -u origin main
```

### Stap 2: Hugging Face Space Aanmaken

1. Ga naar [https://huggingface.co/spaces](https://huggingface.co/spaces)
2. Klik op **"Create new Space"**
3. Vul in:
   - **Space name**: `smart-requirement-editor` (of een andere naam)
   - **SDK**: Selecteer **Gradio**
   - **Hardware**: **CPU Basic** (gratis) is voldoende
   - **Visibility**: Kies **Public** (of Private als je het privé wilt houden)
4. Klik **"Create Space"**

### Stap 3: Bestanden Uploaden

In je nieuwe Space, ga naar de **"Files"** tab en upload deze bestanden:

**Verplichte bestanden:**
- ✅ `app.py` - Gradio interface
- ✅ `smart_agent.py` - Hoofdlogica
- ✅ `requirements.txt` - Dependencies
- ✅ `README.md` - Documentatie

**Optionele bestanden:**
- `cli.py` - Voor command line gebruik
- `GEBRUIK.md` - Gebruikershandleiding

**Upload methode:**
- Klik op "Add file" → "Upload files"
- Sleep de bestanden naar het upload venster
- Klik "Commit changes"

### Stap 4: OpenAI API Key Toevoegen

1. Ga naar **Settings** → **Secrets**
2. Klik **"New secret"**
3. Voeg toe:
   - **Key**: `OPENAI_API_KEY`
   - **Value**: Je OpenAI API key (begint met `sk-proj-...`)
4. Klik **"Add secret"**

### Stap 5: App Aanpassen voor Secrets

Pas `app.py` aan om de secret te gebruiken:

```python
# Voeg toe bovenaan app.py
import os

# In de process_excel_file functie, voeg toe:
def process_excel_file(excel_file, column_name=None, sheet_name=None, use_openai=True):
    # Haal API key uit secrets
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None, "❌ OpenAI API key niet gevonden. Controleer de Space settings."
    
    # ... rest van de code
```

Of gebruik de API key direct uit `smart_agent.py` (die al ingesteld is).

### Stap 6: Wachten op Build

- De app wordt automatisch gebouwd
- Dit duurt meestal 2-5 minuten
- Je ziet de voortgang in de "Logs" tab
- Als het klaar is, verschijnt er een link naar je live app!

## 🔄 Automatische Updates via GitHub

### Option 1: GitHub Repository Verbinden

1. In je HF Space, ga naar **Settings** → **Repository**
2. Voeg je GitHub repository URL toe
3. Elke push naar GitHub triggert automatisch een rebuild

### Option 2: Handmatig Updaten

- Upload nieuwe bestanden via de "Files" tab
- Commit de changes
- De app rebuild automatisch

## 🎯 Je App Delen

Zodra je app live is:

1. Deel de link: `https://huggingface.co/spaces/JOUW_USERNAME/smart-requirement-editor`
2. Iedereen kan nu de app gebruiken zonder installatie!
3. Geen technische kennis nodig - gewoon uploaden en downloaden

## 🐛 Troubleshooting

### App start niet
- Check de "Logs" tab voor foutmeldingen
- Controleer of alle bestanden correct zijn geüpload
- Verifieer dat `requirements.txt` correct is

### OpenAI API errors
- Controleer of de API key correct is ingesteld in Secrets
- Verifieer dat de API key geldig is
- Check de API key usage limits

### Bestand upload werkt niet
- Controleer of het bestand een geldig .xlsx bestand is
- Check de bestandsgrootte (max 100MB voor gratis tier)

## 📊 Monitoring

- **Logs**: Bekijk real-time logs in de "Logs" tab
- **Usage**: Zie gebruik statistieken in de Space dashboard
- **Errors**: Foutmeldingen verschijnen in de logs

## 💡 Tips

1. **Test eerst lokaal**: Test `app.py` lokaal voordat je deploy
2. **Start klein**: Test met een klein Excel-bestand eerst
3. **Monitor usage**: Houd je OpenAI API usage in de gaten
4. **Backup**: Houd een lokale backup van je code

## 🎉 Klaar!

Je app is nu live en klaar om te delen met collega's! 🚀

