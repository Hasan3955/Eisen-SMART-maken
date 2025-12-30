"""
Gradio Web Interface voor SMART Requirement Editor
Geschikt voor deployment op Hugging Face Spaces
"""
import gradio as gr
import pandas as pd
import tempfile
import os
from smart_agent import RequirementAgent, load_excel_requirements, save_excel_requirements

# Check of we op Hugging Face Spaces draaien
HF_SPACE = os.environ.get("SPACE_ID") is not None


def process_excel_file(excel_file, column_name, sheet_name=None, use_openai=True):
    """
    Verwerk een Excel-bestand met eisteksten.
    
    Args:
        excel_file: Uploaded Excel file
        column_name: Naam van de kolom met eisteksten (verplicht)
        sheet_name: Naam van het werkblad (optioneel, gebruikt eerste werkblad als leeg)
        use_openai: Of OpenAI moet worden gebruikt
    
    Returns:
        Tuple: (output_file_path, success_message)
    """
    if excel_file is None:
        return None, "❌ Geen bestand geüpload. Upload eerst een Excel-bestand."
    
    if not column_name or column_name.strip() == "":
        return None, "❌ Kolomnaam is verplicht. Geef de naam op van de kolom met eisteksten."
    
    try:
        # Converteer lege strings naar None voor sheet_name (gebruik eerste werkblad)
        # Zorg ervoor dat None wordt gebruikt, niet een lege string
        # Pandas interpreteert een lege string als een specifieke werkbladnaam!
        if sheet_name is None:
            sheet_name = None  # Blijf None
        elif isinstance(sheet_name, str) and sheet_name.strip() == "":
            sheet_name = None  # Converteer lege string naar None
        else:
            sheet_name = str(sheet_name).strip() if sheet_name else None  # Zorg dat het een string is
        
        # Maak een tijdelijk output bestand
        output_file = tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx')
        output_path = output_file.name
        output_file.close()
        
        # Lees Excel-bestand (sheet_name=None betekent eerste werkblad)
        requirements_data = load_excel_requirements(
            excel_file.name,
            text_column=column_name,
            sheet_name=sheet_name
        )
        
        if not requirements_data:
            return None, "❌ Geen eisteksten gevonden in Excel-bestand. Controleer of de kolomnaam correct is."
        
        # Haal teksten en rij indices op
        requirement_texts = [text for _, text in requirements_data]
        row_indices = [idx for idx, _ in requirements_data]
        
        # Verwerk eisteksten
        agent = RequirementAgent()
        results = agent.improve_batch(requirement_texts)
        
        # Sla op naar Excel
        save_excel_requirements(
            excel_file.name,
            results,
            output_path,
            row_indices=row_indices,
            text_column=column_name,
            sheet_name=sheet_name,
            title_column="Titel",
            improved_column="Verbeterde Tekst",
            type_column="Type"
        )
        
        # Verwijder tijdelijk input bestand
        try:
            os.unlink(excel_file.name)
        except:
            pass
        
        success_msg = f"✅ Succesvol verwerkt!\n\n" \
                     f"• Aantal eisteksten: {len(results)}\n" \
                     f"• Output bestand klaar voor download"
        
        return output_path, success_msg
        
    except Exception as e:
        error_msg = f"❌ Fout bij verwerken: {str(e)}\n\n" \
                   f"Controleer of:\n" \
                   f"• Het bestand een geldig Excel-bestand is (.xlsx)\n" \
                   f"• De kolomnaam correct is (als opgegeven)\n" \
                   f"• Het bestand niet beschadigd is"
        return None, error_msg


# Gradio Interface
with gr.Blocks(title="SMART Requirement Editor", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🎯 SMART Requirement Editor
    
    Verbeter eisteksten in Excel-bestanden volgens SRS/ARS standaarden.
    
    **Hoe het werkt:**
    1. Upload je Excel-bestand met eisteksten
    2. Geef de kolomnaam op met eisteksten (verplicht)
    3. (Optioneel) Geef de werkblad naam op, of laat leeg voor eerste werkblad
    4. Klik op "Verwerk Bestand"
    5. Download het verbeterde Excel-bestand
    
    **Output bevat:**
    - ✅ Alle originele kolommen (inclusief originele eistekst)
    - 📝 Nieuwe kolom: **Titel** (korte titel voor elke eis)
    - ✨ Nieuwe kolom: **Verbeterde Tekst** (herschreven volgens SRS/ARS)
    - 🏷️ Nieuwe kolom: **Type** (functioneel, raakvlak, aspect, ontwerp, proces)
    """)
    
    with gr.Row():
        with gr.Column():
            file_input = gr.File(
                label="📁 Upload Excel-bestand",
                file_types=[".xlsx", ".xls"],
                type="filepath"
            )
            
            column_input = gr.Textbox(
                label="Kolomnaam met eisteksten *",
                placeholder="Bijv: 'Eistekst' of 'Requirement'",
                info="Verplicht: Geef de exacte naam op van de kolom met eisteksten",
                value=""
            )
            
            sheet_input = gr.Textbox(
                label="Werkblad naam",
                placeholder="Laat leeg voor automatisch eerste werkblad",
                info="Optioneel: Laat leeg om automatisch het eerste werkblad te gebruiken. Bijv: 'Eisen' of 'Requirements'",
                value=""
            )
            
            process_btn = gr.Button("🚀 Verwerk Bestand", variant="primary", size="lg")
        
        with gr.Column():
            status_output = gr.Textbox(
                label="Status",
                lines=5,
                interactive=False
            )
            
            file_output = gr.File(
                label="📥 Download Verbeterd Excel-bestand",
                type="filepath"
            )
    
    # Voorbeelden sectie
    gr.Markdown("""
    ### 📋 Voorbeelden
    
    **Input Excel-bestand structuur:**
    | Eistekst |
    |----------|
    | Het systeem moet gebruikers kunnen authenticeren |
    | Het systeem moet data uitwisselen met het CRM systeem |
    
    **Output Excel-bestand bevat:**
    | Eistekst | Titel | Verbeterde Tekst | Type |
    |----------|-------|------------------|------|
    | Het systeem moet... | Gebruikersauthenticatie | Het systeem zal gebruikers... | functioneel |
    """)
    
    # Event handlers
    process_btn.click(
        fn=process_excel_file,
        inputs=[file_input, column_input, sheet_input],
        outputs=[file_output, status_output]
    )
    
    # Footer
    gr.Markdown("""
    ---
    **💡 Tip:** De originele tekst blijft altijd behouden. De verbeterde tekst wordt toegevoegd als nieuwe kolom.
    """)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)

