def run_local_llm(prompt, model="qwen3-coder:30b"):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "keep_alive": "10m",
            "options": {
                "num_ctx": 2048,
                "temperature": 0.2
            }
        }
    )

    data = res.json()

    if "error" in data:
        raise Exception(data["error"])

    return data["response"]