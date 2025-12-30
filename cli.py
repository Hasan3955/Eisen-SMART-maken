"""
CLI voor het verbeteren van eisteksten in Excel-bestanden volgens SRS/ARS standaarden.
"""
import argparse
import os
from smart_agent import (
    RequirementAgent,
    load_excel_requirements, 
    save_excel_requirements
)


def main():
    p = argparse.ArgumentParser(
        description='Verbeter eisteksten in Excel-bestanden volgens SRS/ARS standaarden.'
    )
    p.add_argument('--input', '-i', required=True, help='Input Excel-bestand (.xlsx)')
    p.add_argument('--output', '-o', required=True, help='Output file')
    p.add_argument('--use-openai', action='store_true', help='Gebruik OpenAI om resultaten te verbeteren')
    
    # Excel-specifieke argumenten
    p.add_argument('--column', '-c', help='Naam van de kolom met eisteksten (alleen voor Excel)')
    p.add_argument('--sheet', '-s', help='Naam van het werkblad (alleen voor Excel, standaard: eerste werkblad)')
    p.add_argument('--title-column', default='Titel', help='Naam voor de titelkolom in output (standaard: "Titel")')
    p.add_argument('--improved-column', default='Verbeterde Tekst', 
                   help='Naam voor de verbeterde tekstkolom in output (standaard: "Verbeterde Tekst")')
    p.add_argument('--type-column', default='Type', 
                   help='Naam voor de typekolom in output (standaard: "Type")')
    
    args = p.parse_args()

    # Valideer dat het een Excel-bestand is
    input_ext = os.path.splitext(args.input)[1].lower()
    if input_ext not in ['.xlsx', '.xls']:
        print(f"Fout: Alleen Excel-bestanden (.xlsx, .xls) worden ondersteund. Gegeven: {args.input}")
        return
    
    # Excel-bestand verwerken
    print(f"Lees Excel-bestand: {args.input}")
    requirements_data = load_excel_requirements(
        args.input, 
        text_column=args.column,
        sheet_name=args.sheet
    )
    
    if not requirements_data:
        print("Geen eisteksten gevonden in Excel-bestand.")
        return
    
    # Haal teksten en rij indices op
    requirement_texts = [text for _, text in requirements_data]
    row_indices = [idx for idx, _ in requirements_data]
    
    print(f"Gevonden {len(requirement_texts)} eisteksten")
    print("Verbeter eisteksten...")
    
    # Gebruik RequirementAgent voor eisteksten
    agent = RequirementAgent()
    results = agent.improve_batch(requirement_texts)
    
    # Sla op naar Excel (geef rij indices mee zodat resultaten op juiste plek komen)
    save_excel_requirements(
        args.input,
        results,
        args.output,
        row_indices=row_indices,
        text_column=args.column,
        sheet_name=args.sheet,
        title_column=args.title_column,
        improved_column=args.improved_column,
        type_column=args.type_column
    )
    
    print(f"\nKlaar! Verbeterde Excel-bestand opgeslagen: {args.output}")
    print(f"Verwerkte eisen: {len(results)}")


if __name__ == '__main__':
    main()
