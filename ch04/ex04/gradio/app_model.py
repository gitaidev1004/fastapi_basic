def preprocess_text(text: str) -> str:
    return text.strip().lower()

def postprocess_result(text: str) -> str:
    if 'fastapi' in text:
        return 'Detected FastAPI keyword'
    return f'Processed: {text}'
