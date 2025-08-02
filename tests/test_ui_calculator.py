from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

# Load the calculator HTML file
file_path = f"file:///{os.getcwd()}/calculator/index.html"
driver = webdriver.Chrome()  # Make sure ChromeDriver is installed

def test_addition():
    driver.get(file_path)
    driver.find_element(By.ID, "num1").send_keys("2")
    driver.find_element(By.ID, "num2").send_keys("3")
    driver.find_element(By.XPATH, "//button[text()='+']").click()
    time.sleep(1)
    result = driver.find_element(By.ID, "result").text
    assert result == "Result: 5", f"Expected 5, got {result}"

def test_divide_by_zero():
    driver.get(file_path)
    driver.find_element(By.ID, "num1").send_keys("5")
    driver.find_element(By.ID, "num2").send_keys("0")
    driver.find_element(By.XPATH, "//button[text()='/']").click()
    time.sleep(1)
    result = driver.find_element(By.ID, "result").text
    assert result == "Result: Cannot divide by 0", f"Got {result}"

# Run tests manually
test_addition()
test_divide_by_zero()
print("✅ Selenium tests completed.")

driver.quit()