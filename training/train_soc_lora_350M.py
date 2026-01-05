import torch
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model

# -------------------------------------------------
# CONFIG
# -------------------------------------------------
BASE_MODEL = "facebook/opt-350m"
OUTPUT_DIR = "./soc-lora-opt-350m"
DATA_FILE = "soc_train.jsonl"  # Make sure your JSONL file exists here

# -------------------------------------------------
# LOAD TOKENIZER
# -------------------------------------------------
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
tokenizer.pad_token = tokenizer.eos_token  # For causal LM padding

# -------------------------------------------------
# LOAD BASE MODEL
# -------------------------------------------------
model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    torch_dtype=torch.float32  # Use float32 for CPU stability
)

# -------------------------------------------------
# TOKENIZATION (with labels for causal LM)
# -------------------------------------------------
def tokenize(batch):
    text = batch["prompt"] + batch["response"]
    tokenized = tokenizer(
        text,
        truncation=True,
        padding="max_length",
        max_length=512
    )
    tokenized["labels"] = tokenized["input_ids"].copy()  # Key fix: provide labels
    return tokenized

# -------------------------------------------------
# LOAD DATASET
# -------------------------------------------------
dataset = load_dataset("json", data_files=DATA_FILE)
tokenized = dataset.map(tokenize, remove_columns=["prompt", "response"])

# -------------------------------------------------
# LoRA CONFIGURATION
# -------------------------------------------------
lora_config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["k_proj", "q_proj", "v_proj"],  # OPT uses these modules
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)

model = get_peft_model(model, lora_config)

# -------------------------------------------------
# TRAINING ARGUMENTS
# -------------------------------------------------
training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    per_device_train_batch_size=1,
    gradient_accumulation_steps=8,
    num_train_epochs=3,
    logging_steps=10,
    save_strategy="epoch",
    fp16=False,
    report_to="none"
)

# -------------------------------------------------
# TRAINER
# -------------------------------------------------
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized["train"]
)

# -------------------------------------------------
# START TRAINING
# -------------------------------------------------
trainer.train()

# -------------------------------------------------
# SAVE MODEL AND TOKENIZER
# -------------------------------------------------
model.save_pretrained(OUTPUT_DIR)
tokenizer.save_pretrained(OUTPUT_DIR)

print("✅ LoRA training completed successfully")
