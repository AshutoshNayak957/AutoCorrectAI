from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch

MODEL_PATH = "./my_model"

tokenizer = T5Tokenizer.from_pretrained(MODEL_PATH)

model = T5ForConditionalGeneration.from_pretrained(MODEL_PATH)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model.to(device)

model.eval()

def correct_text(text):

    text = text.strip()

    input_text = f"grammar: {text}"

    input_ids = tokenizer.encode(
        input_text,
        return_tensors="pt",
        max_length=256,
        truncation=True
    ).to(device)

    with torch.no_grad():

        outputs = model.generate(
            input_ids,
            max_length=256,
            num_beams=6,
            early_stopping=True
        )

    corrected = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    ).strip()

    if corrected:

        corrected = corrected[0].upper() + corrected[1:]

        if corrected[-1] not in ".!?":
            corrected += "."

    return corrected
