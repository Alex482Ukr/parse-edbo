# from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import time
from pandas import DataFrame, concat
import os
import random

SPECIALITY_LIST = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9', 'B10', 'B11', 'B12', 'B13', 'B14', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'E1', 'E2', 'E3', 'E4', 'E5', 'E6', 'E7', 'E8', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'G9', 'G10', 'G11', 'G12', 'G13', 'G14', 'G15', 'G16', 'G17', 'G18', 'G19', 'G20', 'G21', 'G22', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'H7', 'I1', 'I2', 'I3', 'I4', 'I5', 'I6', 'I7', 'I8', 'I9', 'I10', 'I11', 'J1', 'J2', 'J3', 'J4', 'J5', 'J6', 'J7', 'J8', 'K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7', 'K8', 'K9', 'K10']
# SPECIALITY_LIST = list(filter(lambda s: 'F' in s, SPECIALITY_LIST))

def wait():
    time.sleep(random.randint(50, 100) / 10)

def parse_offers(htm):
    offers = htm.find_elements(By.CLASS_NAME, "offer")

    offers_data = {
        'url': [],
        'speciality': [],
        'budget': [],
        'contract': [],
        'enrolled': [],
        'study-program': [],
        'ed-form': []
    }

    for i in range(len(offers)):
        offer = offers[i]

        offers_data['url'].append(offer.find_element(By.CLASS_NAME, "btn-success").get_attribute("href"))

        offers_data['speciality'].append(offer.find_element(By.CLASS_NAME, "badge-primary").text)

        try:
            budget = offer.find_element(By.CLASS_NAME, "stats-field-ob").find_element(By.CLASS_NAME, "value").text
            offers_data['budget'].append(int(budget))
        except NoSuchElementException:
            budget = 0
            offers_data['budget'].append(0)

        try:
            contract = offer.find_element(By.CLASS_NAME, "stats-field-oc").find_element(By.CLASS_NAME, "value").text
            offers_data['contract'].append(int(contract))
        except NoSuchElementException:
            contract = 0
            offers_data['contract'].append(0)

        offers_data['enrolled'].append(int(budget) + int(contract))

        program = [el.find_element(By.TAG_NAME, "dd").text for el in
                   offer.find_elements(By.CLASS_NAME, "offer-university-specialities-name")]
        offers_data['study-program'].append(' '.join(program))

        offers_data['ed-form'].append(offer.find_element(By.CLASS_NAME, "offer-education-form-name").find_element(By.TAG_NAME, "dd").text)

    return DataFrame(offers_data)

uni_id = input("Введіть ID закладу в ЄДЕБО: ")
offers_url = f"https://vstup.edbo.gov.ua/offers/?qualification=1&education_base=40&university={uni_id}&course=1"

with webdriver.Chrome() as driver:
    driver.get(offers_url)
    wait()

    driver.find_element(By.ID, "offers-search-button").click()
    wait()

    if int(driver.find_element(By.ID, 'offers-count').text) > 128:
    # if 1:
        df = DataFrame({
        'url': [],
        'speciality': [],
        'budget': [],
        'contract': [],
        'enrolled': [],
        'study-program': [],
        'ed-form': []
    })
        for i in range(len(SPECIALITY_LIST)):
            if i != 0 and i % 25 == 0:
                time.sleep(30)

            driver.get(f"https://vstup.edbo.gov.ua/offers/?qualification=1&education_base=40&speciality={SPECIALITY_LIST[i]}&university={uni_id}&course=1")
            wait()

            try:
                if 'пізніше' in driver.find_element(By.CLASS_NAME, "modal-body ").text:
                    print("Request limit exceeded")
                    break
            except NoSuchElementException:
                pass

            try:
                df_i = parse_offers(driver)
                df = concat((df, df_i))
            except Exception as e:
                print(e, SPECIALITY_LIST[i], uni_id)
    else:
        df = parse_offers(driver)


df.sort_values(by='enrolled', ascending=False, inplace=True)

filepath = f'.\\res\\offers_data_{uni_id}.xlsx'
while 1:
    try:
        df.to_excel(filepath, sheet_name='sheet1', index=False)
        os.startfile(filepath)
        break
    except PermissionError as e:
        print(e, end=' ')
        input()