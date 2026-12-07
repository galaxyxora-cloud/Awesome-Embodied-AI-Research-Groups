"""Fill missing Chinese paper titles with the OPUS Marian translation model."""

import re


# Apply robotics vocabulary only when the corresponding English term is present.
TERM_CORRECTIONS = (
    (r"world[ -]action models?", r"世界(?:行动|行为)(?:模式|模型)", "世界动作模型"),
    (r"vision[ -]language[ -]action models?", r"视觉[\s-]*语言[\s-]*(?:行动|行为)[\s-]*(?:模式|模型)", "视觉–语言–动作模型"),
    (r"dexterous manipulation", r"不规则的操纵|灵巧的?操纵|灵巧的操作", "灵巧操作"),
    (r"human demonstrations?", r"人类(?:示威|演示)", "人类示范"),
    (r"bimanual", r"双体机器人", "双臂机器人"),
    (r"robot(?:ic)? manipulation", r"机器人操纵", "机器人操作"),
    (r"visuomotor", r"维苏莫托尔", "视觉运动"),
    (r"\bpolic(?:y|ies)\b", r"政策", "策略"),
    (r"cross[ -]embodiment", r"跨族裔|跨体现", "跨本体"),
    (r"\btransfer\b", r"转让", "迁移"),
    (r"action chunking", r"行动决赛|行动切片", "动作分块"),
    (r"demonstration data", r"演示数据", "示范数据"),
)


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
                for english, variants, preferred in TERM_CORRECTIONS:
                    if re.search(english, title, re.I):
                        translated = re.sub(variants, preferred, translated)
                translations[title] = translated
    return translations
