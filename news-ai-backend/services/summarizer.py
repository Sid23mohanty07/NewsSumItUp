from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch

model_name = "t5-small"

tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)

def chunk_text(text, max_chunk_size=1500):
    sentences = text.split(". ")
    current = ""
    chunks = []

    for sentence in sentences:
        if len(current) + len(sentence) < max_chunk_size:
            current += sentence + ". "
        else:
            chunks.append(current.strip())
            current = sentence + ". "

    chunks.append(current.strip())
    return chunks


def generate_summary(text):
    try:
        chunks = chunk_text(text)

        final_summary = ""

        for chunk in chunks:
            input_text = "summarize: " + chunk

            inputs = tokenizer.encode(
                input_text,
                return_tensors="pt",
                max_length=512,
                truncation=True
            )

            summary_ids = model.generate(
                inputs,
                max_length=180,
                min_length=60,
                length_penalty=4.0,
                num_beams=4,
                early_stopping=True
            )

            summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
            final_summary += summary + " "

        return final_summary.strip()

    except Exception as e:
        print("Summary Error:", e)
        return text[:400]
