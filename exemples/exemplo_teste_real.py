import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../core"))

from smart_driver import SmartDriver
import api_client

print("=== Exemplo de Teste Real com SmartDriver ===\n")

# 1. Garante que os locators existem no Base44
print("1. Cadastrando locators no Base44...")

locators_para_cadastrar = [
    {
        "name": "wikipedia.search_box",
        "page": "https://www.wikipedia.org",
        "selector_type": "xpath",
        "selector_value": "//input[@name='ERRADO']",  # seletor propositalmente errado
        "semantic_intent": "Campo de busca da Wikipedia",
        "status": "unknown"
    },
    {
        "name": "wikipedia.search_button",
        "page": "https://www.wikipedia.org",
        "selector_type": "xpath",
        "selector_value": "//button[@type='submit']",  # seletor correto
        "semantic_intent": "Botão de busca da Wikipedia",
        "status": "unknown"
    }
]

# Verifica se já existem, senão cria
existentes = api_client.get_locators()
nomes_existentes = [l["name"] for l in existentes]

for loc in locators_para_cadastrar:
    if loc["name"] not in nomes_existentes:
        api_client.create_locator(loc)
        print(f"   ✅ Criado: {loc['name']}")
    else:
        print(f"   ⏭️  Já existe: {loc['name']}")

print()

# 2. Executa o teste usando SmartDriver
print("2. Executando teste...\n")

driver = SmartDriver(headless=False)

try:
    driver.get("https://www.wikipedia.org")

    # Este vai falhar e acionar a autocura
    search_box = driver.find("wikipedia.search_box")

    # Este deve funcionar normalmente
    search_button = driver.find("wikipedia.search_button")

    # Simula uma interação real
    search_box.clear()
    search_box.send_keys("Selenium WebDriver")
    search_button.click()

    print("\n✅ Teste concluído com sucesso!")
    print("📊 Confira o dashboard para ver os eventos registrados.")

except Exception as e:
    print(f"\n❌ Teste falhou: {e}")

finally:
    driver.quit()