"""Excel-bestand processor voor eisteksten."""
import pandas as pd
from typing import List, Optional
from smart_agent import RequirementAgent, RequirementResult


def load_excel_requirements(file_path: str, sheet_name: Optional[str] = None, 
                           text_column: Optional[str] = None) -> pd.DataFrame:
    """Laad eisteksten uit een Excel-bestand.
    
    Args:
        file_path: Pad naar Excel-bestand
        sheet_name: Naam van het werkblad (None = eerste blad)
        text_column: Naam van de kolom met eisteksten (None = eerste kolom)
    
    Returns:
        DataFrame met de eisteksten
    """
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        
        # Als geen kolomnaam is opgegeven, gebruik de eerste kolom
        if text_column is None:
            text_column = df.columns[0]
        
        # Zorg dat de kolom bestaat
        if text_column not in df.columns:
            raise ValueError(f"Kolom '{text_column}' niet gevonden. Beschikbare kolommen: {list(df.columns)}")
        
        return df
    except Exception as e:
        raise ValueError(f"Fout bij laden van Excel-bestand: {e}")


def process_excel_requirements(input_file: str, output_file: str, 
                              openai_api_key: Optional[str] = None,
                              sheet_name: Optional[str] = None,
                              text_column: Optional[str] = None) -> None:
    """Verwerk eisteksten in Excel-bestand en sla verbeterde versie op.
    
    Args:
        input_file: Pad naar input Excel-bestand
        output_file: Pad naar output Excel-bestand
        openai_api_key: OpenAI API key (optioneel)
        sheet_name: Naam van het werkblad (None = eerste blad)
        text_column: Naam van de kolom met eisteksten (None = eerste kolom)
    """
    # Laad Excel-bestand
    print(f"Laden van Excel-bestand: {input_file}")
    df = load_excel_requirements(input_file, sheet_name=sheet_name, text_column=text_column)
    
    if text_column is None:
        text_column = df.columns[0]
    
    print(f"Gevonden {len(df)} rijen in kolom '{text_column}'")
    
    # Initialiseer RequirementAgent
    agent = RequirementAgent(openai_api_key=openai_api_key)
    
    # Verwerk elke eistekst
    results = []
    for idx, row in df.iterrows():
        requirement_text = str(row[text_column]) if pd.notna(row[text_column]) else ""
        
        if requirement_text.strip():
            print(f"Verwerken van regel {idx + 1}/{len(df)}...")
            result = agent.improve_requirement(requirement_text)
            results.append(result)
        else:
            results.append(RequirementResult(title="", improved_text="", requirement_type=""))
    
    # Voeg nieuwe kolommen toe aan DataFrame
    df['Titel'] = [r.title for r in results]
    df['Verbeterde_Eistekst'] = [r.improved_text for r in results]
    df['Type_Eis'] = [r.requirement_type for r in results]
    
    # Hernoem de originele kolom voor duidelijkheid
    if text_column != 'Originele_Eistekst':
        df = df.rename(columns={text_column: 'Originele_Eistekst'})
    
    # Herorden kolommen: Origineel, Titel, Verbeterd, Type
    cols = ['Originele_Eistekst', 'Titel', 'Verbeterde_Eistekst', 'Type_Eis']
    # Voeg andere kolommen toe die al bestonden
    other_cols = [c for c in df.columns if c not in cols]
    df = df[cols + other_cols]
    
    # Sla op naar Excel
    print(f"Opslaan naar: {output_file}")
    df.to_excel(output_file, index=False, engine='openpyxl')
    print(f"Klaar! {len(results)} eisteksten verwerkt.")


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Verwerk eisteksten in Excel-bestand en verbeter ze volgens SRS/ARS standaarden'
    )
    parser.add_argument('--input', '-i', required=True, help='Input Excel-bestand (.xlsx)')
    parser.add_argument('--output', '-o', required=True, help='Output Excel-bestand (.xlsx)')
    parser.add_argument('--sheet', '-s', help='Naam van het werkblad (optioneel)')
    parser.add_argument('--column', '-c', help='Naam van de kolom met eisteksten (optioneel, default: eerste kolom)')
    parser.add_argument('--api-key', help='OpenAI API key (optioneel, kan ook via OPENAI_API_KEY env var)')
    
    args = parser.parse_args()
    
    process_excel_requirements(
        input_file=args.input,
        output_file=args.output,
        openai_api_key=args.api_key,
        sheet_name=args.sheet,
        text_column=args.column
    )

