import pandas as pd
from src.analysis.facts import generate_fact_string
from src.llm.client import generate_expert_report_llama3, generate_expert_report_qwen
from src.evaluation.metrics import evaluate_nlp_accuracy


def run_bakeoff_pipeline(live_df, target_entities: list, gold_standards: dict):
    """The unified data-to-text pipeline."""
    print("\n=======================================================")
    print("INITIATING PIPELINE")
    print("=======================================================\n")

    llama_total_p = 0.0
    llama_total_r = 0.0
    llama_total_f1 = 0.0
    llama_total_ter = 0.0

    qwen_total_p = 0.0
    qwen_total_r = 0.0
    qwen_total_f1 = 0.0
    qwen_total_ter = 0.0

    evaluated = 0

    for entity in target_entities:
        print(f"\n==========================================")
        print(f"TREE TARGET: {entity}")

        clean_name = str(entity).strip()
        tree_data = live_df[live_df['Entity_Name'].str.lower() == clean_name.lower()] if 'Entity_Name' in live_df.columns else pd.DataFrame()

        human_text = gold_standards.get(entity, "No human data provided.")

        fact = generate_fact_string(tree_data, clean_name)
        print(f"\n FACT STRING:\n{fact}")

        if "OFFLINE" in fact or "No human data" in human_text:
            print("⚠️ Skipping evaluation (Offline or no human baseline).")
            continue

        system_prompt = (
            "You are an expert urban forestry AI. Analyze the following symbolic telemetry "
            "data for a tree. Write a professional, 3-sentence biological health report based "
            "ONLY on these facts. Do not invent human medical data, The Data is about Tree Growth Not Human Health. Output ONLY the 3 sentences.\n\n"
            f"DATA: {fact}"
        )

        print("\n--- NEURAL NARRATIVE GENERATION ---")
        llama3_report = generate_expert_report_llama3(system_prompt)
        qwen_report = generate_expert_report_qwen(system_prompt)

        print(f"\n🦙 LLAMA 3.1 REPORT:\n{llama3_report}")
        print(f"\n🧠 QWEN 2.5 REPORT:\n{qwen_report}")

        print("\n--- BERTSCORE EVALUATION ---")

        print("\nScoring Llama 3.1...")
        p_llama, r_llama, f1_llama, ter_llama = evaluate_nlp_accuracy(llama3_report, human_text)

        print("\nScoring Qwen 2.5...")
        p_qwen, r_qwen, f1_qwen, ter_qwen = evaluate_nlp_accuracy(qwen_report, human_text)

        llama_total_p += p_llama
        llama_total_r += r_llama
        llama_total_f1 += f1_llama
        llama_total_ter += ter_llama

        qwen_total_p += p_qwen
        qwen_total_r += r_qwen
        qwen_total_f1 += f1_qwen
        qwen_total_ter += ter_qwen

        evaluated += 1

    if evaluated > 0:
        print("\n" + "="*60)
        print("🏆 OVERALL AVERAGES & DIAGNOSTICS 🏆")
        print("="*60)

        print(f"\n🦙 Llama 3.1 Overall Performance:")
        print(f"  - Semantic Accuracy (F1): {(llama_total_f1 / evaluated):.1%}")
        print(f"  - Factuality (Precision): {(llama_total_p / evaluated):.1%}")
        print(f"  - Meaning Captured (Recall): {(llama_total_r / evaluated):.1%}")
        print(f"  - Word Shift/Errors (TER): {(llama_total_ter / evaluated):.2f} (Lower is better)")

        print(f"\n🧠 Qwen 2.5 Overall Performance:")
        print(f"  - Semantic Accuracy (F1): {(qwen_total_f1 / evaluated):.1%}")
        print(f"  - Factuality (Precision): {(qwen_total_p / evaluated):.1%}")
        print(f"  - Meaning Captured (Recall): {(qwen_total_r / evaluated):.1%}")
        print(f"  - Word Shift/Errors (TER): {(qwen_total_ter / evaluated):.2f} (Lower is better)\n")
