# ai_core/llm/model_loader.py

import os
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from openai import OpenAI


class ModelLoader:

    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "local")

        if self.provider == "openai":
            self.client = OpenAI(
                api_key=os.getenv("OPENAI_API_KEY")
            )
        else:
            model_name = os.getenv("LOCAL_MODEL_NAME", "distilgpt2")
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForCausalLM.from_pretrained(model_name)

    def get_provider(self):
        return self.provider