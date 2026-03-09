# ai_core/llm/inference.py

from ai_core.llm.model_loader import ModelLoader
import torch


model_loader = ModelLoader()


def generate_response(prompt: str, max_tokens: int = 300) -> str:
    provider = model_loader.get_provider()

    if provider == "openai":
        return _openai_generate(prompt, max_tokens)

    else:
        return _local_generate(prompt, max_tokens)


# ----------------------------
# OpenAI Inference
# ----------------------------
def _openai_generate(prompt: str, max_tokens: int) -> str:
    response = model_loader.client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content


# ----------------------------
# Local HuggingFace Inference
# ----------------------------
def _local_generate(prompt: str, max_tokens: int) -> str:
    tokenizer = model_loader.tokenizer
    model = model_loader.model

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_length=max_tokens,
            do_sample=True,
            temperature=0.7,
        )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)