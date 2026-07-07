import click
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select


link = "http://suninjuly.github.io/selects1.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    num1 = int(browser.find_element(By.ID, "num1").text)
    num2 = int(browser.find_element(By.ID, "num2").text)
    sum1=num1+num2
    select = Select(browser.find_element(By.TAG_NAME, "select"))
    #select.select_by_visible_text(str(sum1))
    select.select_by_value(str(sum1))
    browser.find_element(By.TAG_NAME, "button").click()

    #select.select_by_value(str(sum1))

finally:
    # фриз на 10 секунд
    time.sleep(7)
    # закрываем браузер после всех манипуляций
    browser.quit()