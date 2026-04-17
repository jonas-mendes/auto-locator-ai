import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../core"))

import api_client

print("=== Testando api_client ===")

# Listar locators
locators = api_client.get_locators()
print(f"✅ get_locators: {len(locators)} locators encontrados")

# Criar um locator de teste
novo = api_client.create_locator({
    "name": "teste.botao_exemplo",
    "selector_type": "xpath",
    "selector_value": "//button[@id='teste']",
    "semantic_intent": "Botão de teste",
    "status": "unknown"
})
print(f"✅ create_locator: criado com id {novo.get('id')}")

# Atualizar
api_client.update_locator(novo["id"], {"status": "active"})
print(f"✅ update_locator: status atualizado para active")

# Registrar evento
evento = api_client.register_healing_event({
    "locator_name": "teste.botao_exemplo",
    "locator_id": novo["id"],
    "old_selector_value": "//button[@id='antigo']",
    "new_selector_value": "//button[@id='teste']",
    "confidence": 0.9,
    "success": True
})
print(f"✅ register_healing_event: evento registrado com id {evento.get('id')}")

print("\n🎉 api_client funcionando!")