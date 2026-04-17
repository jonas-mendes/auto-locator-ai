from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

print("=== Testando Selenium ===")

options = Options()
# options.add_argument("--headless")  # descomenta se não quiser ver o browser abrir

driver = webdriver.Chrome(options=options)

print("✅ Chrome aberto!")

driver.get("https://www.google.com")
print(f"✅ Navegou para: {driver.title}")

# Testa encontrar um elemento
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("auto locator ai selenium")
print("✅ Elemento encontrado e texto digitado!")

time.sleep(2)
driver.quit()
print("\n🎉 Selenium funcionando!")