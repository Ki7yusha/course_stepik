from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com")

input("Открыто. Enter — закрыть")
driver.quit()