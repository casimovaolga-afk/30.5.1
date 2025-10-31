from selenium import webdriver
from selenium.webdriver.common.by import By

# Создаём драйвер Chrome
driver = webdriver.Chrome(executable_path="./chromedriver.exe")

# Настраиваем неявное ожидание всех элементов
driver.implicitly_wait(10)  # ждет до 10 секунд появления элементов

# Открываем страницу "Мои питомцы"
driver.get("https://petfriends.skillfactory.ru/my_pets")

# Находим все карточки питомцев
images = driver.find_elements(By.CSS_SELECTOR, ".card-deck .card-img-top")
names = driver.find_elements(By.CSS_SELECTOR, ".card-deck .card-title")
ages = driver.find_elements(By.CSS_SELECTOR, ".card-deck .card-text")

# Проверяем, что каждый питомец имеет фото, имя и возраст
for i in range(len(names)):
    print(f"Питомец {i+1}: {names[i].text}, возраст: {ages[i].text}")
    if images[i].get_attribute("src") == "":
        print("Фото отсутствует!")
    else:
        print("Фото есть.")

# Закрываем браузер после теста
driver.quit()
