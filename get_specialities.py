from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import time
from string import ascii_uppercase

url = 'https://vstup.edbo.gov.ua/offers/'

with webdriver.Chrome() as driver:
    driver.get(url)
    time.sleep(2)
    list_el = driver.find_element(By.ID, 'offers-search-speciality')
    specialities = [el.get_attribute('value') for el in driver.find_elements(By.TAG_NAME, 'option')]

specialities = list(filter(lambda s: not ('-' in s or set(ascii_uppercase).isdisjoint(set(s))), specialities))
print(specialities)