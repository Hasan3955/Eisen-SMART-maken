# 🚀 Deployment Instructies

## GitHub Repository Setup

### 1. Maak een nieuwe GitHub Repository

1. Ga naar [GitHub](https://github.com/new)
2. Repository naam: `smart-requirement-editor` (of een andere naam)
3. Kies **Public** of **Private**
4. Klik **"Create repository"**

### 2. Push Code naar GitHub

```bash
# In je project directory
git init
git add .
git commit -m "Initial commit: SMART Requirement Editor with Gradio interface"

# Voeg je GitHub repository toe (vervang YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/smart-requirement-editor.git
git branch -M main
git push -u origin main
```

## Hugging Face Spaces Deployment

### Stap 1: Maak een Hugging Face Account

1. Ga naar [Hugging Face](https://huggingface.co/join)
2. Maak een gratis account

### Stap 2: Maak een nieuwe Space

1. Ga naar [Hugging Face Spaces](https://huggingface.co/spaces)
2. Klik **"Create new Space"**
3. Vul in:
   - **Space name**: `smart-requirement-editor`
   - **SDK**: **Gradio**
   - **Hardware**: **CPU Basic** (gratis)
   - **Visibility**: **Public** (of Private)
4. Klik **"Create Space"**

### Stap 3: Upload Bestanden

In je nieuwe Space:

1. Ga naar de **"Files"** tab
2. Klik **"Add file"** → **"Upload files"**
3. Upload deze bestanden:
   - ✅ `app.py`
   - ✅ `smart_agent.py`
   - ✅ `cli.py` (optioneel)
   - ✅ `requirements.txt`
   - ✅ `README.md`
   - ✅ `GEBRUIK.md` (optioneel)

### Stap 4: Voeg OpenAI API Key Toe

1. In je Space, ga naar **Settings** → **Secrets**
2. Klik **"New secret"**
3. Voeg toe:
   - **Key**: `OPENAI_API_KEY`
   - **Value**: Je OpenAI API key (begint met `sk-proj-...`)
4. Klik **"Add secret"**

**Let op:** De API key staat ook in `smart_agent.py` als fallback, maar het is beter om Secrets te gebruiken voor productie.

### Stap 5: Wacht op Build

- De app wordt automatisch gebouwd (2-5 minuten)
- Check de **"Logs"** tab voor voortgang
- Als het klaar is, krijg je een link naar je live app!

## Automatische Updates via GitHub

### Option 1: GitHub Repository Verbinden (Aanbevolen)

1. In je HF Space, ga naar **Settings** → **Repository**
2. Voeg je GitHub repository URL toe:
   ```
   https://github.com/YOUR_USERNAME/smart-requirement-editor
   ```
3. Klik **"Save"**
4. Elke push naar GitHub triggert nu automatisch een rebuild!

### Option 2: Handmatig Updaten

- Upload nieuwe bestanden via de "Files" tab
- Commit de changes
- De app rebuild automatisch

## Je App Delen

Zodra je app live is:

**Link formaat:**
```
https://huggingface.co/spaces/YOUR_USERNAME/smart-requirement-editor
```

**Delen:**
- Deel de link met collega's
- Geen installatie nodig
- Werkt in elke browser
- Automatische updates via GitHub

## Troubleshooting

### App start niet
- ✅ Check de **"Logs"** tab voor foutmeldingen
- ✅ Controleer of alle bestanden correct zijn geüpload
- ✅ Verifieer dat `requirements.txt` correct is
- ✅ Check of `app.py` de juiste imports heeft

### OpenAI API errors
- ✅ Controleer of de API key correct is ingesteld in **Secrets**
- ✅ Verifieer dat de API key geldig is
- ✅ Check de API key usage limits op OpenAI dashboard

### Bestand upload werkt niet
- ✅ Controleer of het bestand een geldig .xlsx bestand is
- ✅ Check de bestandsgrootte (max 100MB voor gratis tier)
- ✅ Verifieer dat de kolomnaam correct is (als opgegeven)

### Build faalt
- ✅ Check de **"Logs"** tab voor specifieke foutmeldingen
- ✅ Verifieer dat alle dependencies in `requirements.txt` staan
- ✅ Controleer Python versie (HF Spaces gebruikt Python 3.10)

## Monitoring

- **Logs**: Real-time logs in de **"Logs"** tab
- **Usage**: Gebruik statistieken in het Space dashboard
- **Errors**: Foutmeldingen verschijnen in de logs
- **API Usage**: Monitor OpenAI API usage op [OpenAI Dashboard](https://platform.openai.com/usage)

## Tips

1. **Test eerst lokaal**: Test `app.py` lokaal voordat je deploy
   ```bash
   python app.py
   ```

2. **Start klein**: Test met een klein Excel-bestand eerst

3. **Monitor usage**: Houd je OpenAI API usage in de gaten

4. **Backup**: Houd een lokale backup van je code

5. **Version control**: Gebruik Git voor versiebeheer

## Klaar! 🎉

Je app is nu live en klaar om te delen met collega's! 🚀

**Volgende stappen:**
- Deel de link met je team
- Monitor het gebruik
- Update de code via GitHub voor automatische updates

