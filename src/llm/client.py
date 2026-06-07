import requests
import ollama


def generate_expert_report_llama3(fact_strings):
    """Passes the Fact Strings to your local Llama instance."""
    system_prompt = """You are the Cli-Res AI Assistant.
    Write a brief TREE Daily Health Report based ONLY on the provided facts.
    Keep it under 2 paragraphs. Do not hallucinate."""

    combined_facts = "\n".join(fact_strings)

    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.1:8b",
        "prompt": f"{system_prompt}\n\nFacts:\n{combined_facts}",
        "stream": False
    }

    print("🦙 Prompting Local Llama 3.1...")
    response = requests.post(url, json=payload)
    return response.json()['response']


def generate_expert_report_qwen(prompt_text):
    response = ollama.chat(
        model='qwen2.5',
        messages=[{'role': 'user', 'content': prompt_text}]
    )
    return response['message']['content']
