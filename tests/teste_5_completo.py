from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import requests
import api_client
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3"

print("=== Teste Completo: Selenium + Ollama + Base44 ===\n")

# 1. Cria locator com seletor errado
print("1. Criando locator de teste no Base44...")
locator = api_client.create_locator({
    "name": "wikipedia.search_box",
    "page": "https://www.wikipedia.org",
    "selector_type": "xpath",
    "selector_value": "//input[@name='ERRADO']",
    "semantic_intent": "Campo de busca da Wikipedia",
    "status": "unknown"
})
print(f"   ✅ Locator criado: {locator['id']}\n")

# 2. Abre browser e navega
options = Options()
driver = webdriver.Chrome(options=options)
driver.get("https://www.wikipedia.org")
time.sleep(3)

# 3. Tenta seletor errado
print("2. Tentando seletor errado...")
try:
    driver.find_element(By.XPATH, locator["selector_value"])
    print("   Elemento encontrado (não deveria!)")
except:
    print("   ✅ Falhou como esperado — ativando autocura...\n")

# 4. Ollama sugere novo seletor
print("3. Pedindo ao Ollama novo seletor...")
html_snippet = driver.page_source[:3000]  # envia parte do HTML pra contexto
prompt = f"""
Você é especialista em Selenium XPath. O seletor "//input[@name='ERRADO']" não funcionou.
Intenção: "Campo de busca da Wikipedia".
Aqui está parte do HTML da página:
{html_snippet}

Responda APENAS com o XPath correto, sem explicações, sem markdown, sem aspas.
"""
res = requests.post(OLLAMA_URL, json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False})
novo_seletor = res.json()["response"].strip()
print(f"   ✅ Ollama sugeriu: {novo_seletor}\n")

# 5. Testa novo seletor
print("4. Testando novo seletor...")
sucesso = False
try:
    elemento = driver.find_element(By.XPATH, novo_seletor)
    sucesso = True
    print(f"   ✅ Elemento encontrado!\n")
except Exception as e:
    print(f"   ❌ Falhou: {e}\n")

driver.quit()

# 6. Registra no Base44
print("5. Registrando no Base44...")
api_client.update_locator(locator["id"], {
    "selector_value": novo_seletor,
    "status": "healed" if sucesso else "broken"
})
api_client.register_healing_event({
    "locator_name": locator["name"],
    "locator_id": locator["id"],
    "page": locator["page"],
    "old_selector_value": "//input[@name='ERRADO']",
    "new_selector_type": "xpath",
    "new_selector_value": novo_seletor,
    "confidence": 0.85,
    "model_used": OLLAMA_MODEL,
    "success": sucesso
})
print(f"   ✅ Registrado!\n")
print("🎉 Concluído! Confira o dashboard.")