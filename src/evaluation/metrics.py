import torch
from bert_score import score
from torchmetrics.text import TranslationEditRate


def evaluate_nlp_accuracy(ai_text, human_text):
    """Uses Neural Embeddings (BERTScore) and Edit Distance (TER) to grade AI accuracy."""
    print(" Vectorizing semantic space using BERTScore...")

    ai_str = str(ai_text)
    human_str = str(human_text)

    # --- BERTSCORE MATH ---
    P, R, F1 = score([ai_str], [human_str], lang="en", verbose=False)

    assert isinstance(P, torch.Tensor)
    assert isinstance(R, torch.Tensor)
    assert isinstance(F1, torch.Tensor)

    p_val = torch.mean(P).item()
    r_val = torch.mean(R).item()
    f1_val = torch.mean(F1).item()

    # --- TER MATH (TorchMetrics) ---
    ter_metric = TranslationEditRate()
    ter_tensor = ter_metric([ai_str], [[human_str]])
    ter_score = ter_tensor.item()

    # --- THE DASHBOARD ---
    print("\n---  NLP EVALUATION RESULTS ---")
    print(f"Precision (Factuality): {p_val:.4f}")
    print(f"Recall (Meaning Captured): {r_val:.4f}")
    print(f"F1-Score (Overall Semantic Accuracy): {f1_val:.4f}")
    print(f"TER (Translation Edit Rate): {(ter_score * 100):.2f} (Note: Closer to 0 is better!)")

    if f1_val > 0.83:
        print("PASS: Grounded Enough.")
    else:
        print("FAIL: Hallucination detected.")

    return p_val, r_val, f1_val, ter_score
