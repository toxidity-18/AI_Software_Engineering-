from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://example.com/login')

username = driver.find_element(By.ID, 'username')
password = driver.find_element(By.ID, 'password')
login_btn = driver.find_element(By.ID, 'loginBtn')

# Test valid credentials
username.send_keys('testuser')
password.send_keys('securepass')
login_btn.click()

success_msg = driver.find_element(By.ID, 'welcome').text
print("Test Result:", success_msg)

driver.quit()
