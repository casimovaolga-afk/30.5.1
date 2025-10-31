from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Создаём драйвер Chrome
driver = webdriver.Chrome(executable_path="./chromedriver.exe")

# Открываем страницу "Мои питомцы"
driver.get("https://petfriends.skillfactory.ru/my_pets")

# Создаём объект WebDriverWait для явных ожиданий
wait = WebDriverWait(driver, 10)

# Явное ожидание таблицы питомцев
table = wait.until(EC.presence_of_element_located((By.ID, "all_my_pets")))

# Явное ожидание первой строки таблицы
first_pet_row = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#all_my_pets tbody tr")))

# Получаем все строки таблицы
rows = driver.find_elements(By.CSS_SELECTOR, "#all_my_pets tbody tr")

# Выводим информацию о каждом питомце
for row in rows:
    cells = row.find_elements(By.TAG_NAME, "td")
    print(f"Питомец: {cells[0].text}, порода: {cells[1].text}, возраст: {cells[2].text}")

# Закрываем браузер после теста
driver.quit()
