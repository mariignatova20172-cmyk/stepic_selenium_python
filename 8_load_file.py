from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

link="https://suninjuly.github.io/file_input.html"
browser = webdriver.Chrome()
browser.get(link)
name=browser.find_element(By.NAME,"firstname")
surname=browser.find_element(By.NAME,"lastname")
email=browser.find_element(By.NAME,"email")
name_value="f"
surname_value="b"
email_value="v@k"
name.send_keys(name_value)
surname.send_keys(surname_value)
email.send_keys(email_value)
forfiles=browser.find_element(By.ID,"file")
current_dir = os.path.abspath(os.path.dirname(__file__))    # получаем путь к директории текущего исполняемого файла 
file_path = os.path.join(current_dir, 'file.txt')           # добавляем к этому пути имя файла 
forfiles.send_keys(file_path)
submit=browser.find_element(By.TAG_NAME,"button")
submit.click()
time.sleep(10)
browser.quit()
