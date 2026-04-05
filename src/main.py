import argparse
import json

def run_phase_legal(output_file=None):
    from .legal.obligations import partition_obligations

    obligations = partition_obligations()
    print("=== LEGAL OBLIGATIONS ===")
    print("Personal:", obligations["personal_obligations"])
    print("Institutional (handled):", obligations["institutional_handled"])
    if output_file:
        with open(output_file, "w") as f:
            json.dump(obligations, f, indent=2)
    return obligations

def run_phase_logistics():
    from .logistics.flights import search_flights, get_routing_constraint
    from .logistics.accommodation import find_pousadas_near_sueste, draft_whatsapp_message
    from .logistics.tpa import calculate_tpa

    print("\n=== LOGISTICS ===")
    print("Routing constraint:", get_routing_constraint())
    flights = search_flights("2025-05-01", "2025-05-30")
    print("Flights:", flights)
    pousadas = find_pousadas_near_sueste()
    print("Nearby pousadas:", [p["name"] for p in pousadas])
    tpa = calculate_tpa(30)
    print(f"TPA total: R$ {tpa}")
    if pousadas:
        msg = draft_whatsapp_message(pousadas[0]["name"], "2025-05-01", "2025-05-31")
        print("Draft WhatsApp to pousada:\n", msg)

def run_phase_health():
    from .health.risks import get_yellow_fever_requirement, get_leptospirosis_risk
    from .health.facilities import local_medical_facilities
    from .health.insurance import expedition_insurance_criteria

    print("\n=== HEALTH ===")
    print(get_yellow_fever_requirement())
    print(get_leptospirosis_risk())
    print("Medical facilities:", local_medical_facilities())
    print("Insurance criteria:", expedition_insurance_criteria())

def run_phase_comms():
    from .comms.email import draft_institutional_email
    from .comms.whatsapp import draft_camila_message, draft_pousada_message

    print("\n=== COMMUNICATIONS ===")
    email = draft_institutional_email("departamento@ufrpe.br", "2025-05-01", "Permit in progress")
    print("Email to UFRPE:\n", email["body"])
    camila_msg = draft_camila_message(include_pt_phrase=True)
    print("\nWhatsApp to Camila:\n", camila_msg)
    pousada_msg = draft_pousada_message("Pousada do Sueste", "2025-05-01")
    print("\nWhatsApp to pousada:\n", pousada_msg)

def run_phase_language(interactive=False):
    from .language.curriculum import Curriculum
    from .language.pronunciation import pronunciation_feedback_loop
    from .language.phrases import get_phrase_for_camila

    print("\n=== LANGUAGE ===")
    curr = Curriculum()
    flashcards = curr.generate_flashcards()
    print(f"Generated {len(flashcards)} flashcards for Week 1.")
    if interactive:
        print("Pronunciation loop demo:")
        phrase = get_phrase_for_camila()
        print(f"Special phrase for Camila: '{phrase}'")
        pronunciation_feedback_loop(phrase)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=["all", "legal", "logistics", "health", "comms", "language"], default="all")
    parser.add_argument("--output", help="Output file for legal phase JSON")
    parser.add_argument("--interactive", action="store_true", help="Run interactive pronunciation loop")
    args = parser.parse_args()

    if args.phase == "all":
        run_phase_legal(args.output)
        run_phase_logistics()
        run_phase_health()
        run_phase_comms()
        run_phase_language(args.interactive)
    elif args.phase == "legal":
        run_phase_legal(args.output)
    elif args.phase == "logistics":
        run_phase_logistics()
    elif args.phase == "health":
        run_phase_health()
    elif args.phase == "comms":
        run_phase_comms()
    elif args.phase == "language":
        run_phase_language(args.interactive)

if __name__ == "__main__":
    main()
