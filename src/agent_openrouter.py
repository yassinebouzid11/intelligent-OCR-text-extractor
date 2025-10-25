import requests

API_KEY = "" 
API_URL = "https://openrouter.ai/api/v1/chat/completions"

def ask_openrouter(prompt: str) -> str:
    """Send a prompt to OpenRouter (e.g., Mistral model) and return the response."""
    if not prompt.strip():
        return "No prompt provided."

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "OCR Assistant"
    }

    data = {
        "model": "mistralai/mistral-7b-instruct", 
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


        choices = result.get("choices", [])
        if choices and "message" in choices[0]:
            return choices[0]["message"]["content"].strip()
        return str(result)
    except Exception as e:
        return f"⚠️ OpenRouter API Error: {e}"
