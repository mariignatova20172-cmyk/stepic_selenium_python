from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
import math

link="http://suninjuly.github.io/explicit_wait2.html"
browser = webdriver.Chrome()
browser.get(link)

WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"),"$100")
    )
button=browser.find_element(By.ID, "book")
button.click()

x_el=browser.find_element(By.ID, "input_value")
x=int(x_el.text)
y=str(math.log(abs(12*math.sin(x))))
answer=browser.find_element(By.ID, "answer")
answer.send_keys(y)
submit=browser.find_element(By.ID,"solve")
submit.click()
time.sleep(10)
browser.quit()
