import click
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

link = "https://suninjuly.github.io/registration2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    input1 = browser.find_element(By.XPATH, "//input[@placeholder='Input your first name']")
    # for element in elements:
    input1.send_keys("Valeriy")
    input2 = browser.find_element(By.XPATH, "//input[@placeholder='Input your last name']")
    # for element in elements:
    input2.send_keys("Zhmishenko")
    input3 = browser.find_element(By.XPATH, "//input[@placeholder='Input your email']")
    # for element in elements:
    input3.send_keys("Valeriy@glek.cum")
    # input1 = browser.find_element(By.XPATH,"//label[text()='First name*']")
    # input1.send_keys("Ivan")
    # input2 = browser.find_element(By.XPATH,"//label[text()='Last name*']")
    # input2.send_keys("Petrov")
    # input3 = browser.find_element(By.XPATH,"//label[text()='Email*']")
    # input3.send_keys("Petrov")
    # input3 = browser.find_element(By.CLASS_NAME, "city")
    # input3.send_keys("Smolensk")
    # input4 = browser.find_element(By.ID, "country")
    # input4.send_keys("Russia")
    button = browser.find_element(By.XPATH, "//button[@type='submit']")
    button.click()
    # Проверяем, что смогли зарегистрироваться
    # ждем загрузки страницы
    time.sleep(1)

    # находим элемент, содержащий текст
    welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
    # записываем в переменную welcome_text текст из элемента welcome_text_elt
    welcome_text = welcome_text_elt.text

    # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта
    assert "Congratulations! You have successfully registered!" == welcome_text
    print("Successfully registered!") 
finally:
    # фриз на 10 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла