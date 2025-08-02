# /fine_tune/prepare_codealpaca_dataset.py

import os
import sys
import json
from datasets import load_dataset

# ✅ Get the root directory (parent of the directory containing this script)
current_dir = os.path.dirname(os.path.abspath(__file__))  # fine_tune directory
ROOT_DIR = os.path.dirname(current_dir)  # root directory

# Insert at the beginning to prioritize local modules over installed packages
sys.path.insert(0, ROOT_DIR)

print(f"Current script directory: {current_dir}")
print(f"Root directory: {ROOT_DIR}")

# Try to import with better error handling
try:
    # Force reload if backend was already imported
    if 'backend' in sys.modules:
        del sys.modules['backend']
    if 'backend.logger' in sys.modules:
        del sys.modules['backend.logger']
    
    from backend.logger import logger
    print("✅ Successfully imported logger")
except ImportError as e:
    print(f"❌ Import error: {e}")
    # Fallback: try direct import
    backend_path = os.path.join(ROOT_DIR, 'backend')
    sys.path.insert(0, backend_path)
    
    import importlib.util
    spec = importlib.util.spec_from_file_location("logger", os.path.join(backend_path, "logger.py"))
    logger_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(logger_module)
    logger = logger_module.logger
    print("✅ Successfully imported logger using fallback method")

OUTPUT_PATH = "fine_tune/processed/codealpaca_20k.jsonl"

def prepare_dataset():
    try:
        logger.info("🚀 Starting CodeAlpaca dataset preparation...")
        logger.info(f"📁 Output path: {OUTPUT_PATH}")

        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

        logger.info("⬇️  Downloading CodeAlpaca-20k dataset...")
        dataset = load_dataset("sahil2801/CodeAlpaca-20k")
        data = dataset["train"]

        logger.info(f"📊 Dataset loaded. Total records: {len(data)}")

        formatted_data = []

        for example in data:
            instruction = example["instruction"].strip()
            input_text = example["input"].strip()
            output = example["output"].strip()

            prompt = f"### Instruction:\n{instruction}\n"
            if input_text:
                prompt += f"\n### Input:\n{input_text}\n"
            prompt += f"\n### Response:\n{output}"

            formatted_data.append({"text": prompt})

        logger.info(f"💾 Writing formatted data to {OUTPUT_PATH} ...")
        with open(OUTPUT_PATH, "w") as f:
            for ex in formatted_data:
                f.write(json.dumps(ex) + "\n")

        logger.info(f"✅ Dataset preparation complete. Saved {len(formatted_data)} records.")

    except Exception:
        logger.exception("❌ Exception occurred during dataset preparation.")

if __name__ == "__main__":
    prepare_dataset()