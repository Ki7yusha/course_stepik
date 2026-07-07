# подготовка для теста
# открываем страницу первого товара
# данный сайт не существует, этот код приведен только для примера
import click
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.action_chains import ActionChains
link = "https://ozon.ru/t/3hgW5VY"

try:
    browser = webdriver.Chrome()
    browser.get(link)
    browser.get("https://ozon.ru/t/3hgW5VY")
    time.sleep(7)
# добавляем товар в корзину
    add_button = browser.find_element(By.CSS_SELECTOR, "div[data-widget=\"webAddToCart\"] button")
    # browser.execute_script("arguments[0].scrollIntoView(true);", add_button)
    ActionChains(browser).move_to_element(add_button).click().perform()
    time.sleep(3)
    add_button.click()
    # print(add_button.text)
finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()