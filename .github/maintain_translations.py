"""Fill missing Chinese paper titles with the OPUS Marian translation model."""

import re


def translate_titles(titles):
    from transformers import MarianMTModel, MarianTokenizer
    import torch

    model_id = "Helsinki-NLP/opus-mt-en-zh"
    revision = "408d9bc410a388e1d9aef112a2daba955b945255"
    tokenizer = MarianTokenizer.from_pretrained(model_id, revision=revision)
    model = MarianMTModel.from_pretrained(model_id, revision=revision).eval()
    translations = {}
    with torch.inference_mode():
        for offset in range(0, len(titles), 12):
            batch = titles[offset:offset + 12]
            inputs = tokenizer(batch, padding=True, truncation=True, return_tensors="pt")
            outputs = model.generate(**inputs, max_new_tokens=150)
            for title, translated in zip(batch, tokenizer.batch_decode(outputs, skip_special_tokens=True), strict=True):
                if not re.search(r"[\u3400-\u9fff]", translated):
                    raise ValueError(f"No Chinese translation generated for {title!r}")
                translations[title] = translated
    return translations
