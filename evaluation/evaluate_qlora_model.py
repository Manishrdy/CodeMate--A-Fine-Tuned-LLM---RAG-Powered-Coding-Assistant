from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
import torch

BASE_MODEL_ID = "google/gemma-7b-it"  # use the exact model used during training
ADAPTER_PATH = "./gemma-qlora-finetuned"

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_ID)

# Load base model
base_model = AutoModelForCausalLM.from_pretrained(BASE_MODEL_ID, torch_dtype=torch.float16)

# Load adapter
model = PeftModel.from_pretrained(base_model, ADAPTER_PATH)

# Use CUDA if available
device = "cuda" if torch.cuda.is_available() else "cpu"
model = model.to(device)

# Evaluate
inputs = tokenizer("Explain quicksort in python", return_tensors="pt").to(device)
outputs = model.generate(**inputs, max_new_tokens=100)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
