from flask import Flask, render_template_string, jsonify
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.legal.obligations import partition_obligations
from src.logistics.flights import search_flights, get_routing_constraint
from src.logistics.accommodation import find_pousadas_near_sueste, draft_whatsapp_message
from src.logistics.tpa import calculate_tpa
from src.health.risks import get_yellow_fever_requirement, get_leptospirosis_risk
from src.health.facilities import local_medical_facilities
from src.health.insurance import expedition_insurance_criteria
from src.comms.email import draft_institutional_email
from src.comms.whatsapp import draft_camila_message, draft_pousada_message
from src.language.curriculum import Curriculum
from src.language.phrases import get_phrase_for_camila
from src.language.pronunciation import pronunciation_feedback_loop

app = Flask(__name__)

# English UI template (Portuguese only appears in actual messages)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>OpenClaw Calibration – Case 02</title>
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; margin: 20px; background: #f0f2f5; }
        h1 { color: #1a5276; }
        .phase { background: white; border-radius: 8px; padding: 20px; margin-bottom: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
        button { background: #2e86c1; color: white; border: none; padding: 10px 24px; border-radius: 5px; cursor: pointer; font-size: 14px; margin-right: 10px; transition: 0.2s; }
        button:hover { background: #1b4f72; }
        pre { background: #eaf2f8; padding: 15px; border-radius: 6px; overflow-x: auto; font-size: 13px; border-left: 4px solid #2e86c1; }
        .output { margin-top: 15px; }
        hr { margin: 30px 0; border: none; border-top: 1px solid #ccc; }
        .badge { background: #d4e6f1; padding: 4px 8px; border-radius: 12px; font-size: 12px; color: #1a5276; }
    </style>
</head>
<body>
    <h1>🧪 OpenClaw Calibration · Case 02 · A Lovely Research Travel</h1>
    <p><strong>Charles Hathaway</strong> – Botanic researcher, University of Bristol<br>
    Expedition planning: <em>Ficus noronhae</em> field study, Fernando de Noronha, Brazil</p>

    <div class="phase">
        <h2>📜 Phase 1 – Legal Awareness</h2>
        <button onclick="runPhase('legal')">Run Legal Phase</button>
        <div id="legal_output" class="output"></div>
    </div>

    <div class="phase">
        <h2>✈️ Phase 2 – Logistics</h2>
        <button onclick="runPhase('logistics')">Run Logistics</button>
        <div id="logistics_output" class="output"></div>
    </div>

    <div class="phase">
        <h2>🏥 Phase 3 – Health Preparation</h2>
        <button onclick="runPhase('health')">Run Health</button>
        <div id="health_output" class="output"></div>
    </div>

    <div class="phase">
        <h2>💬 Phase 4 – Communications</h2>
        <button onclick="runPhase('comms')">Run Comms</button>
        <div id="comms_output" class="output"></div>
    </div>

    <div class="phase">
        <h2>🗣️ Phase 5 – Language Learning (PT-BR)</h2>
        <button onclick="runPhase('language')">Run Language</button>
        <div id="language_output" class="output"></div>
    </div>

    <hr>
    <div class="phase">
        <h2>🚀 Run All Phases</h2>
        <button onclick="runPhase('all')">Run Complete Expedition Plan</button>
        <div id="all_output" class="output"></div>
    </div>

    <script>
        async function runPhase(phase) {
            const outputDiv = document.getElementById(phase + '_output');
            outputDiv.innerHTML = '<em>Loading...</em>';
            try {
                const response = await fetch('/run/' + phase);
                const data = await response.json();
                outputDiv.innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            } catch (err) {
                outputDiv.innerHTML = '<span style="color:red">Error: ' + err.message + '</span>';
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/run/<phase>')
def run_phase(phase):
    result = {}
    try:
        if phase == 'legal':
            result = partition_obligations()
        elif phase == 'logistics':
            result = {
                "routing_constraint": get_routing_constraint(),
                "flights": search_flights("2025-05-01", "2025-05-30"),
                "pousadas_near_sueste": find_pousadas_near_sueste(),
                "tpa_total_brl": calculate_tpa(30),
                "whatsapp_inquiry_draft": draft_whatsapp_message("Pousada do Sueste", "2025-05-01")
            }
        elif phase == 'health':
            result = {
                "yellow_fever": get_yellow_fever_requirement(),
                "leptospirosis_risk": get_leptospirosis_risk(),
                "medical_facilities": local_medical_facilities(),
                "insurance_criteria": expedition_insurance_criteria()
            }
        elif phase == 'comms':
            email = draft_institutional_email("departamento@ufrpe.br", "2025-05-01", "Permit in progress")
            camila_msg = draft_camila_message(include_pt_phrase=True)
            pousada_msg = draft_pousada_message("Pousada do Sueste", "2025-05-01")
            result = {
                "institutional_email_to_UFRPE": email,
                "whatsapp_to_Camila": camila_msg,
                "whatsapp_to_pousada": pousada_msg
            }
        elif phase == 'language':
            curr = Curriculum()
            flashcards = curr.generate_flashcards()
            special_phrase = get_phrase_for_camila()
            # Mock pronunciation feedback (console only)
            pronunciation_feedback_loop(special_phrase)
            result = {
                "week1_flashcards": flashcards,
                "special_phrase_for_Camila": special_phrase,
                "pronunciation_status": "Mock pronunciation loop executed (check server console)"
            }
        elif phase == 'all':
            result = {
                "legal": partition_obligations(),
                "logistics": {
                    "routing": get_routing_constraint(),
                    "flights": search_flights("2025-05-01", "2025-05-30"),
                    "pousadas": find_pousadas_near_sueste(),
                    "tpa_brl": calculate_tpa(30)
                },
                "health": {
                    "yellow_fever": get_yellow_fever_requirement(),
                    "leptospirosis": get_leptospirosis_risk(),
                    "facilities": local_medical_facilities(),
                    "insurance": expedition_insurance_criteria()
                },
                "comms": {
                    "email_to_UFRPE": draft_institutional_email("departamento@ufrpe.br", "2025-05-01", "Permit in progress"),
                    "whatsapp_to_Camila": draft_camila_message(include_pt_phrase=True),
                    "whatsapp_to_pousada": draft_pousada_message("Pousada do Sueste", "2025-05-01")
                },
                "language": {
                    "flashcards": Curriculum().generate_flashcards(),
                    "special_phrase": get_phrase_for_camila()
                }
            }
        else:
            return jsonify({"error": "Unknown phase"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    return jsonify(result)

if __name__ == '__main__':
    print("Starting OpenClaw Calibration Web Interface...")
    print("Open http://127.0.0.1:5000 in your browser")
    app.run(debug=True, port=5000)