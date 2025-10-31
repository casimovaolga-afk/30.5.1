import time  # для ожидания
from selenium import webdriver  # для управления браузером
from selenium.webdriver.chrome.service import Service  # для указания пути к chromedriver

# Указываем путь к chromedriver.exe
service = Service(r"C:\Users\EHT\Desktop\30.5.1\chromedriver.exe")

# Создаём объект браузера Chrome
driver = webdriver.Chrome(service=service)

# Открываем сайт PetFriends
driver.get("https://petfriends.skillfactory.ru/")

# Выводим заголовок страницы в консоль
print(driver.title)

# Ждём 10 секунд, чтобы успеть увидеть браузер
time.sleep(10)

# Закрываем браузер
driver.quit()
