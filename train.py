import os
os.environ["WANDB_DISABLED"] = "true"

from datasets import load_dataset
from transformers import (
    T5Tokenizer,
    T5ForConditionalGeneration,
    Trainer,
    TrainingArguments
)

# -----------------------------
# LOAD DATASET
# -----------------------------
dataset = load_dataset("grammarly/coedit")

# Keep only grammar correction samples
dataset = dataset["train"].filter(
    lambda x: x["task"] == "gec"
)

# Small subset for training
small_dataset = dataset.select(range(2000))

# Train-test split
split_dataset = small_dataset.train_test_split(test_size=0.1)

train_dataset = split_dataset["train"]
eval_dataset = split_dataset["test"]

# -----------------------------
# LOAD MODEL
# -----------------------------
model_name = "t5-small"

tokenizer = T5Tokenizer.from_pretrained(model_name)

model = T5ForConditionalGeneration.from_pretrained(model_name)

# -----------------------------
# PREPROCESS FUNCTION
# -----------------------------
def preprocess(example):

    input_text = "grammar: " + example["src"]

    target_text = example["tgt"]

    model_inputs = tokenizer(
        input_text,
        max_length=128,
        truncation=True,
        padding="max_length"
    )

    labels = tokenizer(
        target_text,
        max_length=128,
        truncation=True,
        padding="max_length"
    )

    model_inputs["labels"] = labels["input_ids"]

    return model_inputs

# -----------------------------
# TOKENIZATION
# -----------------------------
tokenized_train = train_dataset.map(
    preprocess,
    remove_columns=train_dataset.column_names
)

tokenized_eval = eval_dataset.map(
    preprocess,
    remove_columns=eval_dataset.column_names
)

# -----------------------------
# TRAINING SETTINGS
# -----------------------------
training_args = TrainingArguments(

    output_dir="./results",

    num_train_epochs=3,

    per_device_train_batch_size=2,

    learning_rate=2e-4,

    weight_decay=0.01,

    save_steps=500,

    save_total_limit=2,

    logging_steps=50,

    logging_dir="./logs",

    eval_strategy="steps",

    eval_steps=500,

    load_best_model_at_end=True
)

# -----------------------------
# TRAINER
# -----------------------------
trainer = Trainer(

    model=model,

    args=training_args,

    train_dataset=tokenized_train,

    eval_dataset=tokenized_eval
)

# -----------------------------
# TRAIN MODEL
# -----------------------------
trainer.train()

# -----------------------------
# SAVE MODEL
# -----------------------------
model.save_pretrained("./my_model")

tokenizer.save_pretrained("./my_model")

print("Training completed!")