import click
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os


link = "https://suninjuly.github.io/file_input.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)
    input1 = browser.find_element(By.NAME, 'firstname')
    input1.send_keys('Alexey')
    input2 = browser.find_element(By.NAME, 'lastname')
    input2.send_keys('Malyutin')
    input3 = browser.find_element(By.NAME, 'email')
    input3.send_keys('alexmal@male.cum')
    element = browser.find_element(By.CSS_SELECTOR, '[type="file"]')
    print(element)
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, 'File.txt')  # добавляем к этому пути имя файла
    print(file_path)
    element.send_keys(file_path)
    button = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
    button.click()
finally:
    time.sleep(5)
    browser.quit()