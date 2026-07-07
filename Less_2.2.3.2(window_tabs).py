import click
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os
import math

link = "http://suninjuly.github.io/redirect_accept.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    def calc(x):
        return str(math.log(abs(12 * math.sin(int(x)))))


    btn1 = browser.find_element(By.TAG_NAME, 'button')
    btn1.click()
    tabs = browser.window_handles
    browser.switch_to.window(tabs[1])
    x_element = browser.find_element(By.ID, 'input_value')
    x = x_element.text
    y = calc(x)
    input1 = browser.find_element(By.ID, 'answer')
    input1.send_keys(y)
    btn2 = browser.find_element(By.TAG_NAME, 'button')
    btn2.click()

finally:
    time.sleep(5)
    browser.quit()