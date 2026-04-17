# 🤖 Auto-Locator AI

Sistema de **autocura de locators** para testes automatizados com Selenium.
Quando um seletor falha, a IA (Ollama) analisa o HTML da página e sugere um novo seletor automaticamente — sem intervenção humana.

---

## Como funciona

Teste roda → Seletor falha → Ollama analisa o HTML → Sugere novo seletor → Valida → Atualiza no Base44


---

## Pré-requisitos

- Python 3.10+
- Google Chrome instalado
- [Ollama](https://ollama.com) instalado com o modelo `llama3`
- Conta no [Base44](https://base44.com)

---

## Instalação

```bash
# 1. Clone o projeto
git clone https://github.com/seu-usuario/auto-locator-ai.git
cd auto-locator-ai

# 2. Instale as dependências
pip install selenium requests

# 3. Configure o Base44
# Edite o config.py com sua API Key e App ID

# 4. Inicie o Ollama
ollama run llama3
Configuração (config.py)
BASE44_API_KEY = "sua_api_key"
BASE44_APP_ID  = "seu_app_id"
BASE44_URL     = "https://api.base44.com/api/apps/{app_id}/entities"
Uso
from core.smart_driver import SmartDriver

driver = SmartDriver()
driver.get("https://sua-aplicacao.com/login")

# Busca o elemento — cura automaticamente se necessário
campo = driver.find("login.email_field")
campo.send_keys("usuario@email.com")

driver.quit()
Dashboard
Acesse o dashboard Base44 para visualizar:

Status de todos os locators
Histórico completo de curas
Taxa de sucesso da IA
Confiança média por evento

## Arquitetura

| Componente | Descrição |
|---|---|
| `smart_driver.py` | Driver inteligente com autocura embutida |
| `api_client.py` | Integração com a API do Base44 |
| `config.py` | Configurações de ambiente |
| Dashboard (Base44) | Interface visual para monitoramento |

# Limitações

Sites com proteção anti-bot (Cloudflare, reCAPTCHA) podem bloquear o Selenium
Projetado para uso em sistemas internos e ambientes de QA

# Tecnologias

Selenium
Ollama + LLaMA 3
Base44
Python 3

---