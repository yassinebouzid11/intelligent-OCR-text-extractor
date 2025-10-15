import requests

API_KEY = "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"  # Replace with your actual key
API_URL = "https://openrouter.ai/api/v1/chat/completions"

def ask_openrouter(prompt: str) -> str:
    """Send a prompt to OpenRouter (e.g., Mistral model) and return the response."""
    if not prompt.strip():
        return "No prompt provided."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        # Optional but recommended: identify your app
        "HTTP-Referer": "http://localhost",
        "X-Title": "OCR Assistant"
    }

    data = {
        "model": "mistralai/mistral-7b-instruct",  # ✅ free & lightweight model
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that summarizes OCR text."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 300
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        result = response.json()

        # Extract assistant reply
        choices = result.get("choices", [])
        if choices and "message" in choices[0]:
            return choices[0]["message"]["content"].strip()
        return str(result)
    except Exception as e:
        return f"⚠️ OpenRouter API Error: {e}"
