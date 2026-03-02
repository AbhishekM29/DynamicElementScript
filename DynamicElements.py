from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Initialize WebDriver (example: Chrome)
driver = webdriver.Chrome()

# Open target page
driver.get("https://example.com")

# Define a reusable wait object
wait = WebDriverWait(driver, 10)  # 10 seconds timeout

# Example 1: Wait until element is visible
dynamic_element = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//button[text()='Click Me']"))
)
dynamic_element.click()

# Example 2: Wait until element is clickable
clickable_element = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='username']"))
)
clickable_element.send_keys("my_username")

# Example 3: Wait until presence of multiple elements
items = wait.until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, "list-item"))
)
for item in items:
    print(item.text)

# Example 4: Custom condition (e.g., wait until text changes)
wait.until(lambda d: d.find_element(By.ID, "status").text == "Loaded")

driver.quit()