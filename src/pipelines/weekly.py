import pandas as pd
from src.analysis.facts import analyze_tree_data
from src.llm.quality import generate_with_quality_gates


def run_weekly_pipeline(live_df, target_entities):
    """Processes cleaned telemetry data and generates the final Qwen dashboard."""
    print("\n Qwen 2.5 is analyzing the forest. Please wait...")

    offline_trees = []
    active_reports = []

    if isinstance(live_df, pd.DataFrame) and 'Entity_Name' in live_df.columns:
        live_df['Entity_Name'] = live_df['Entity_Name'].astype(str).str.strip()

    total_failed = 0

    for tree in target_entities:
        clean_tree_name = str(tree).strip()

        if isinstance(live_df, pd.DataFrame) and 'Entity_Name' in live_df.columns:
            tree_data = live_df[live_df['Entity_Name'].str.lower() == clean_tree_name.lower()]
        else:
            tree_data = pd.DataFrame()

        live_fact = analyze_tree_data(tree_data, clean_tree_name)

        if "OFFLINE" in live_fact:
            offline_trees.append(tree)
            continue

        system_prompt = (
            "You are an expert urban forestry AI. Analyze the following symbolic telemetry "
            "data for a tree. Write a professional, 3-sentence biological health report based "
            "ONLY on these facts. Do not invent human medical data. Do not include any introductory "
            "or concluding phrases like 'Here is the report' or 'Based on the data'. Output ONLY the 3 sentences.\n\n"
            f"DATA: {live_fact}"
        )

        print(f" Generating and grading narrative for {clean_tree_name}...")

        final_report, passed = generate_with_quality_gates(system_prompt, live_fact)

        if not passed:
            total_failed += 1

        active_reports.append(f"**{tree}**\n{final_report}\n")

    # FINAL WEEKLY REPORT FORMATTING
    print("\n" + "="*60)
    print(" FINAL WEEKLY REPORT GENERATED")
    print("="*60 + "\n")
    print(f"Total Trees Analyzed: {len(target_entities)}")
    print(f"Total Trees Failed QA: {total_failed}\n")
    print("="*60 + "\n")

    print("**Weekly Urban Forestry Health Report**\n")

    if offline_trees:
        print("**System Alert: Hardware & Connectivity (Offline Sensors)**")
        print("The following monitoring targets have transitioned to a 'NEWLY OFFLINE' status, indicating a sudden cessation of telemetry data this week:")
        for offline_tree in offline_trees:
            print(f"* {offline_tree}")
        print("\nThis abrupt loss of signal suggests an issue with sensor hardware, battery depletion, or network connectivity rather than a biological decline. Further field investigation is recommended to restore proper functioning and data collection for these specific units.\n")

    if active_reports:
        print("**Biological Health Summaries (Active Sensors)**\n")
        for report in active_reports:
            print(report)
