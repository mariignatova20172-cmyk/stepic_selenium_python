from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

link="http://suninjuly.github.io/redirect_accept.html"
browser = webdriver.Chrome()
browser.get(link)

submit=browser.find_element(By.TAG_NAME,"button")
submit.click()

new_tab=browser.window_handles[1]
browser.switch_to.window(new_tab)



x_el=browser.find_element(By.ID, "input_value")
x=int(x_el.text)
y=str(math.log(abs(12*math.sin(x))))
answer=browser.find_element(By.ID, "answer")
answer.send_keys(y)
submit=browser.find_element(By.TAG_NAME,"button")
submit.click()
time.sleep(10)
browser.quit()
