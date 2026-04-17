import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../core"))

import config

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3"  # troca se usar outro modelo

print("=== Testando conexão com Ollama ===")

res = requests.post(OLLAMA_URL, json={
    "model": OLLAMA_MODEL,
    "prompt": "Responda apenas: OK",
    "stream": False
})

print("Status:", res.status_code)
print("Resposta:", res.json()["response"])
print("\n🎉 Ollama funcionando!")