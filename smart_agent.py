"""
SMART Requirement Editor Agent

Verbetert eisteksten in Excel-bestanden volgens SRS/ARS standaarden.
- Classificeert automatisch het type eis (Functioneel, Raakvlak, Aspect, Ontwerp, Proces)
- Genereert korte titels
- Herschrijft tekst volgens juiste formaten ZONDER extra informatie toe te voegen
"""
import os
import re
import json
from typing import List, Optional, Tuple
from dataclasses import dataclass

# ============================================================================
# CONFIGURATIE
# ============================================================================

# OpenAI API key wordt gehaald uit environment variable OPENAI_API_KEY
# Voor lokale ontwikkeling: stel OPENAI_API_KEY in als environment variable
# Voor Hugging Face Spaces: voeg toe als Secret in Space settings

# ============================================================================
# IMPORTS
# ============================================================================

try:
    from openai import OpenAI
    openai_available = True
except Exception:
    openai_available = False
    OpenAI = None

try:
    import pandas as pd
    pandas_available = True
except Exception:
    pandas_available = False
    pd = None


# ============================================================================
# DATA STRUCTUREN
# ============================================================================

@dataclass
class RequirementResult:
    """Resultaat van een verbeterde eistekst."""
    title: str                    # Korte titel voor de eis
    improved_text: str            # Herschreven tekst volgens SRS/ARS format
    requirement_type: str         # Type: functioneel, raakvlak, aspect, ontwerp, proces_*


# ============================================================================
# REQUIREMENT AGENT - Hoofdklasse voor het verbeteren van eisteksten
# ============================================================================


class RequirementAgent:
    """Verbetert eisteksten volgens SRS en ARS standaarden.
    
    Classificeert eisteksten en herschrijft ze volgens de juiste formaten:
    - SRS (Systems Requirements): Functioneel, Raakvlak, Aspect, Ontwerp
    - ARS (Administrative Requirements): Proces (werkzaamheden/deliverables)
    """

    REQUIREMENT_TYPES = {
        'functioneel': {
            'name': 'Functionele Eisen',
            'format': '<systeem> zal <functioneren> met <SMART-prestaties>',
            'keywords': ['functie', 'functionaliteit', 'doet', 'kan', 'moet kunnen', 'verwerkt', 'genereert']
        },
        'raakvlak': {
            'name': 'Raakvlak Eisen',
            'format': '<systeem> moet <raakvlak> naar/van <ander systeem> met <SMART-prestaties>',
            'keywords': ['interface', 'koppeling', 'uitwisseling', 'communicatie', 'integratie', 'api', 'koppelt']
        },
        'aspect': {
            'name': 'Aspect Eisen',
            'format': '<systeem> zorgt/faciliteert <aspect> met <SMART prestatie>',
            'keywords': ['betrouwbaarheid', 'beschikbaarheid', 'veiligheid', 'kwaliteit', 'prestatie', 'onderhoudbaarheid', 'duurzaamheid']
        },
        'ontwerp': {
            'name': 'Ontwerp Eisen',
            'format': '<systeem> zal passen / zal zijn <grens / voorgeschreven oplossing>',
            'keywords': ['architectuur', 'technologie', 'standaard', 'platform', 'framework', 'moet voldoen aan', 'conform']
        },
        'proces_werkzaamheden': {
            'name': 'Procesvereiste (Werkzaamheden)',
            'format': '<organisatie> zal <activiteit uitvoeren> met / op <SMART beschrijving kwaliteit / planning>',
            'keywords': ['werkzaamheden', 'activiteit', 'uitvoeren', 'proces', 'werkwijze', 'procedure']
        },
        'proces_deliverables': {
            'name': 'Procesvereiste (Deliverables)',
            'format': '<product> bevat / is <SMART-beschrijving inhoud / kwaliteit>',
            'keywords': ['deliverable', 'product', 'document', 'rapport', 'oplevering', 'levert', 'bevat']
        }
    }

    def __init__(self, openai_api_key: Optional[str] = None):
        # Haal API key uit parameter, environment variable, of None
        self.openai_api_key = openai_api_key or os.environ.get("OPENAI_API_KEY")
        self.client = None
        if self.openai_api_key and openai_available:
            self.client = OpenAI(api_key=self.openai_api_key)

    def improve_requirement(self, requirement_text: str) -> RequirementResult:
        """Verbetert een eistekst en genereert titel + verbeterde tekst."""
        if not requirement_text or not requirement_text.strip():
            return RequirementResult(
                title="",
                improved_text="",
                requirement_type="onbekend"
            )

        # Classificeer het type eis
        req_type = self._classify_requirement_type(requirement_text)
        
        # Gebruik OpenAI om te verbeteren als beschikbaar
        if self.client is not None:
            try:
                return self._improve_with_openai(requirement_text, req_type)
            except Exception as e:
                print(f"OpenAI fout: {e}, gebruik fallback")
        
        # Fallback naar heuristische verbetering
        return self._improve_heuristic(requirement_text, req_type)

    def _classify_requirement_type(self, text: str) -> str:
        """Classificeert het type eis op basis van keywords."""
        text_lower = text.lower()
        
        # Check voor elk type op basis van keywords
        for req_type, info in self.REQUIREMENT_TYPES.items():
            for keyword in info['keywords']:
                if keyword in text_lower:
                    return req_type
        
        # Default: probeer te bepalen op basis van structuur
        if any(word in text_lower for word in ['systeem', 'system']):
            if any(word in text_lower for word in ['naar', 'van', 'met', 'koppelt']):
                return 'raakvlak'
            return 'functioneel'
        
        return 'functioneel'  # Default

    def _improve_with_openai(self, text: str, req_type: str) -> RequirementResult:
        """Gebruik OpenAI om de eistekst te verbeteren volgens SRS/ARS formaten."""
        type_info = self.REQUIREMENT_TYPES[req_type]
        
        prompt = f"""Je bent een expert in het herformuleren van eisteksten volgens SRS/ARS standaarden.

KRITIEKE REGELS:
1. Voeg GEEN nieuwe informatie toe die niet in de originele tekst staat
2. Schrijf ALTIJD een complete, natuurlijke, goedlopende Nederlandse zin
3. Gebruik GEEN placeholders zoals <systeem>, <functioneren>, <...> in het resultaat
4. Vervang alle placeholders door echte woorden uit de originele tekst
5. De output moet een normale Nederlandse zin zijn die direct leesbaar is

Originele eistekst: "{text}"

Type eis: {type_info['name']}
Format template (alleen als referentie): {type_info['format']}

Opdracht:
1. Genereer een korte, duidelijke titel (max 10 woorden) gebaseerd op de originele tekst
2. Herschrijf de originele tekst volgens de structuur van het format, maar:
   - Gebruik ALLEEN woorden en informatie uit de originele tekst
   - Schrijf een complete, goedlopende Nederlandse zin
   - Geen placeholders, geen <...>, geen template-syntax
   - Behoud de volledige betekenis van de originele tekst

Voorbeelden van FOUTE output (gebruik dit NIET):
- "<systeem> zal <stoelen voor panamawiel lagering> voorzien van <stelbouten>"
- "Het systeem zal <functioneren> met <SMART-prestaties>"

Voorbeelden van GOEDE output:
- "Het systeem zal stoelen voor panamawiel lagering voorzien van stelbouten en krimparme ondergieting, en na plaatsing de stelbouten verwijderen en de gaten waterdicht afdichten"
- Een normale, complete Nederlandse zin zonder enige placeholder-syntax

Geef je antwoord in JSON formaat:
{{
    "title": "korte titel",
    "improved_text": "complete Nederlandse zin zonder placeholders, alleen informatie uit originele tekst"
}}

Antwoord alleen met de JSON, geen extra tekst."""

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400,
                response_format={"type": "json_object"}
            )
            
            result_json = json.loads(response.choices[0].message.content)
            improved_text = result_json.get('improved_text', text)
            
            # Verwijder eventuele achtergebleven placeholders (<...>)
            # Dit is een veiligheidsmaatregel voor het geval de AI toch placeholders gebruikt
            if '<' in improved_text and '>' in improved_text:
                # Vervang placeholders door de originele tekst als fallback
                improved_text = text
            
            return RequirementResult(
                title=result_json.get('title', ''),
                improved_text=improved_text,
                requirement_type=req_type
            )
        except Exception as e:
            print(f"Fout bij OpenAI call: {e}")
            return self._improve_heuristic(text, req_type)

    def _improve_heuristic(self, text: str, req_type: str) -> RequirementResult:
        """Heuristische verbetering zonder OpenAI - alleen herformuleren, geen extra info."""
        type_info = self.REQUIREMENT_TYPES[req_type]
        
        # Genereer een simpele titel gebaseerd op originele tekst
        words = text.split()[:8]  # Eerste 8 woorden
        title = ' '.join(words)
        if len(title) > 60:
            title = title[:57] + '...'
        
        # Behoud originele tekst - alleen herformuleren volgens format (geen extra info)
        improved = text.strip()
        
        return RequirementResult(
            title=title,
            improved_text=improved,
            requirement_type=req_type
        )

    def improve_batch(self, requirements: List[str]) -> List[RequirementResult]:
        """Verbetert meerdere eisteksten."""
        results = []
        for req in requirements:
            if req and req.strip():
                results.append(self.improve_requirement(req))
        return results


# ============================================================================
# EXCEL FUNCTIES - Voor het lezen en schrijven van Excel-bestanden
# ============================================================================


def load_excel_requirements(excel_path: str, text_column: str = None, sheet_name: str = None) -> List[Tuple[int, str]]:
    """Laad eisteksten uit een Excel-bestand.
    
    Args:
        excel_path: Pad naar het Excel-bestand
        text_column: Naam van de kolom met eisteksten (None = eerste tekstkolom)
        sheet_name: Naam van het werkblad (None = eerste werkblad)
    
    Returns:
        Lijst van tuples (rij_index, eistekst)
    """
    if not pandas_available:
        raise ImportError("pandas is vereist voor Excel-ondersteuning. Installeer met: pip install pandas openpyxl")
    
    # Converteer lege strings naar None
    if text_column and isinstance(text_column, str) and text_column.strip() == "":
        text_column = None
    # Zorg dat sheet_name None is als het leeg is (pandas interpreteert lege string als specifieke naam!)
    if sheet_name is None:
        pass  # Blijf None
    elif isinstance(sheet_name, str) and sheet_name.strip() == "":
        sheet_name = None
    else:
        sheet_name = str(sheet_name).strip()  # Zorg dat het een string is
    
    try:
        # Lees Excel-bestand (sheet_name=None betekent eerste werkblad)
        # Als sheet_name None is, gebruikt pandas automatisch het eerste werkblad
        result = pd.read_excel(excel_path, sheet_name=sheet_name, engine='openpyxl')
        
        # Als sheet_name=None en er zijn meerdere sheets, krijg je een dict terug
        if isinstance(result, dict):
            # Gebruik het eerste werkblad
            df = list(result.values())[0]
        else:
            df = result
        
        # Zoek de tekstkolom
        if text_column is None:
            # Zoek de eerste kolom met tekst (niet alleen nummers)
            for col in df.columns:
                if df[col].dtype == 'object':  # Tekstkolom
                    text_column = col
                    break
            if text_column is None:
                raise ValueError("Geen tekstkolom gevonden in Excel-bestand")
        
        if text_column not in df.columns:
            raise ValueError(f"Kolom '{text_column}' niet gevonden. Beschikbare kolommen: {list(df.columns)}")
        
        # Haal eisteksten op
        requirements = []
        for idx, row in df.iterrows():
            text = str(row[text_column]).strip()
            if text and text.lower() != 'nan' and text.lower() != 'none':
                requirements.append((idx, text))
        
        return requirements
    
    except Exception as e:
        raise Exception(f"Fout bij lezen van Excel-bestand: {e}")


def save_excel_requirements(excel_path: str, results: List[RequirementResult], 
                           output_path: str, row_indices: List[int] = None,
                           text_column: str = None, 
                           sheet_name: str = None, 
                           title_column: str = "Titel",
                           improved_column: str = "Verbeterde Tekst",
                           type_column: str = "Type"):
    """Sla verbeterde eisteksten op naar een Excel-bestand.
    
    Args:
        excel_path: Pad naar het originele Excel-bestand
        results: Lijst van RequirementResult objecten
        output_path: Pad waar het nieuwe Excel-bestand wordt opgeslagen
        row_indices: Lijst van rij indices waar de resultaten moeten komen (None = gebruik enumerate)
        text_column: Naam van de originele tekstkolom
        sheet_name: Naam van het werkblad
        title_column: Naam voor de nieuwe titelkolom
        improved_column: Naam voor de nieuwe verbeterde tekstkolom
        type_column: Naam voor de nieuwe typekolom
    """
    if not pandas_available:
        raise ImportError("pandas is vereist voor Excel-ondersteuning. Installeer met: pip install pandas openpyxl")
    
    # Converteer lege strings naar None
    if text_column and isinstance(text_column, str) and text_column.strip() == "":
        text_column = None
    # Zorg dat sheet_name None is als het leeg is (pandas interpreteert lege string als specifieke naam)
    if sheet_name is None:
        pass  # Blijf None
    elif isinstance(sheet_name, str) and sheet_name.strip() == "":
        sheet_name = None
    else:
        sheet_name = str(sheet_name).strip()  # Zorg dat het een string is
    
    try:
        # Lees origineel Excel-bestand (sheet_name=None betekent eerste werkblad)
        # Als sheet_name None is, gebruikt pandas automatisch het eerste werkblad
        result = pd.read_excel(excel_path, sheet_name=sheet_name, engine='openpyxl')
        
        # Als sheet_name=None en er zijn meerdere sheets, krijg je een dict terug
        if isinstance(result, dict):
            # Gebruik het eerste werkblad
            df = list(result.values())[0]
        else:
            df = result
        
        # Voeg nieuwe kolommen toe (alleen als ze nog niet bestaan)
        if title_column not in df.columns:
            df[title_column] = ""
        if improved_column not in df.columns:
            df[improved_column] = ""
        if type_column not in df.columns:
            df[type_column] = ""
        
        # Vul de resultaten in op de juiste rijen
        # Gebruik row_indices als die zijn opgegeven, anders enumerate
        if row_indices is not None:
            # Gebruik de opgegeven rij indices
            for idx, result_obj in zip(row_indices, results):
                if idx < len(df):
                    df.at[idx, title_column] = result_obj.title
                    df.at[idx, improved_column] = result_obj.improved_text
                    df.at[idx, type_column] = result_obj.requirement_type
        else:
            # Fallback: gebruik enumerate (oude gedrag)
            for i, result_obj in enumerate(results):
                if i < len(df):
                    df.at[i, title_column] = result_obj.title
                    df.at[i, improved_column] = result_obj.improved_text
                    df.at[i, type_column] = result_obj.requirement_type
        
        # Sla op - behoud exact hetzelfde aantal rijen als input
        df.to_excel(output_path, index=False, engine='openpyxl')
        print(f"Excel-bestand opgeslagen: {output_path}")
        print(f"Aantal verwerkte eisen: {len(results)}")
        print(f"Totaal aantal rijen in output: {len(df)}")
    
    except Exception as e:
        raise Exception(f"Fout bij schrijven van Excel-bestand: {e}")
