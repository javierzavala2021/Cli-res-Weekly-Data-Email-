from src.llm.client import generate_expert_report_qwen
from src.evaluation.metrics import evaluate_nlp_accuracy


def generate_with_quality_gates(prompt_text, fact_string):
    """Runs Qwen up to 3 times, checking sentence count, banned words, and BERTScore precision >= 0.85."""
    max_retries = 3
    attempts = 0
    passed = False
    final_report = ""
    ai_report = ""
    current_prompt = prompt_text

    while attempts < max_retries and not passed:
        ai_report = generate_expert_report_qwen(current_prompt)

        # 1. STRUCTURAL TEST: Count the sentences (<= 4 sentences)
        sentences = [s for s in ai_report.split('.') if len(s.strip()) > 3]
        passed_length = len(sentences) <= 4

        # 2. HALLUCINATION TEST: Check for banned human medical words
        banned_words = ["blood pressure", "heart rate", "patient", "pulse", "human"]
        has_banned_words = any(banned_word in ai_report.lower() for banned_word in banned_words)

        # 3. FACTUALITY TEST: Run BERTScore using the Data String as the "Answer Key"
        p_val = 0.0
        try:
            p_val, r_val, f1_val, ter_score = evaluate_nlp_accuracy(ai_report, fact_string)
            passed_precision = p_val >= 0.85
        except Exception as e:
            print(f"   ⚠️ Evaluator error: {e}. Defaulting precision check to False.")
            passed_precision = False

        if passed_length and not has_banned_words and passed_precision:
            final_report = ai_report
            passed = True
        else:
            attempts += 1
            print(f"   ⚠️ QA Failed on Attempt {attempts}/{max_retries}.")
            print(f"      - Length OK? {passed_length} ({len(sentences)} sentences)")
            print(f"      - No Banned Words? {not has_banned_words}")
            print(f"      - Precision >= 85%? {passed_precision} (Scored: {p_val:.2f})")

            current_prompt += (
                f"\nWARNING: Your last attempt failed quality assurance. "
                f"Ensure you write 3 sentences, avoid medical terms, and strictly follow the math."
            )

    if not passed:
        print(f"   ❌ Generation failed strict QA after 3 attempts. Using last attempt.")
        final_report = ai_report

    return final_report, passed
