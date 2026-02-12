from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time


# Chrome options to avoid bot detection
chrome_options = Options()
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option("useAutomationExtension", False)
chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36")

# Selenium 4.6+ automatically manages ChromeDriver
driver = webdriver.Chrome(options=chrome_options)


# Remove webdriver property to avoid detection
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

#Smartprix
driver.get('https://www.smartprix.com/mobiles')
time.sleep(2)

driver.find_element(by= By.XPATH, value = '/html/body/div/main/aside/div/div[5]/div[2]/label[1]/input').click()
time.sleep(2)


driver.find_element(by = By.XPATH, value = '/html/body/div/main/aside/div/div[5]/div[2]/label[2]/input').click()
time.sleep(3)




# clic on load more button 
old_height = driver.execute_script("return document.body.scrollHeight")

while True:

    driver.find_element(by = By.XPATH, value = '/html/body/div/main/div[1]/div[2]/div[3]').click()
    time.sleep(4)

    new_height = driver.execute_script("return document.body.scrollHeight")
    print(old_height)
    print(new_height)


    if new_height == old_height:
        break

    old_height = new_height
    time.sleep(2)


html = driver.page_source
with open("smartprix.html", "w", encoding="utf-8") as f:
    f.write(html)





























# Keep browser open for 30 seconds (or press Ctrl+C in terminal to close)
time.sleep(1000)

# Close the browser
driver.quit()