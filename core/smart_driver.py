from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import requests
from core import api_client
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3"

BY_MAP = {
    "xpath": By.XPATH,
    "css": By.CSS_SELECTOR,
    "id": By.ID,
    "name": By.NAME,
    "class": By.CLASS_NAME,
    "tag": By.TAG_NAME,
}

class SmartDriver:
    def __init__(self, headless=False):
        options = Options()
        if headless:
            options.add_argument("--headless")
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(3)

    def get(self, url):
        self.driver.get(url)
        time.sleep(2)

    def find(self, locator_name):
        """Busca o locator no Base44 e tenta encontrar o elemento. Se falhar, autocura."""
        # Busca locator no Base44
        locators = api_client.get_locators()
        locator = next((l for l in locators if l["name"] == locator_name), None)

        if not locator:
            raise Exception(f"Locator '{locator_name}' não encontrado no Base44.")

        by = BY_MAP.get(locator["selector_type"], By.XPATH)

        # Tenta encontrar normalmente
        try:
            elemento = self.driver.find_element(by, locator["selector_value"])
            api_client.update_locator(locator["id"], {"status": "active"})
            print(f"✅ [{locator_name}] Elemento encontrado.")
            return elemento
        except:
            print(f"⚠️  [{locator_name}] Falhou — tentando autocura...")
            return self._heal(locator)

    def _heal(self, locator):
        """Pede ao Ollama um novo seletor e testa."""
        html_snippet = self.driver.page_source[:4000]

        prompt = f"""
Você é especialista em Selenium. O seletor {locator['selector_type']} "{locator['selector_value']}" não funcionou.
Intenção do elemento: "{locator.get('semantic_intent', locator['name'])}".
HTML da página:
{html_snippet}

Responda APENAS com o valor do seletor XPath correto, sem explicações, sem markdown, sem aspas.
"""
        res = requests.post(OLLAMA_URL, json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False})
        novo_seletor = res.json()["response"].strip()
        print(f"   🤖 Ollama sugeriu: {novo_seletor}")

        sucesso = False
        elemento = None
        try:
            elemento = self.driver.find_element(By.XPATH, novo_seletor)
            sucesso = True
            print(f"   ✅ Autocura bem-sucedida!")
        except:
            print(f"   ❌ Autocura falhou.")

        # Atualiza Base44
        api_client.update_locator(locator["id"], {
            "selector_value": novo_seletor if sucesso else locator["selector_value"],
            "selector_type": "xpath" if sucesso else locator["selector_type"],
            "status": "healed" if sucesso else "broken",
            "heal_count": (locator.get("heal_count") or 0) + 1
        })
        api_client.register_healing_event({
            "locator_name": locator["name"],
            "locator_id": locator["id"],
            "page": self.driver.current_url,
            "old_selector_type": locator["selector_type"],
            "old_selector_value": locator["selector_value"],
            "new_selector_type": "xpath",
            "new_selector_value": novo_seletor,
            "confidence": 0.85,
            "model_used": OLLAMA_MODEL,
            "success": sucesso,
            "prompt_used": prompt
        })

        if not sucesso:
            raise Exception(f"Não foi possível curar o locator '{locator['name']}'.")

        return elemento

    def quit(self):
        self.driver.quit()