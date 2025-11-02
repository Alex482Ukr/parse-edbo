# from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import time
from pandas import DataFrame

uni_id = "28"
offers_url = f"https://vstup.edbo.gov.ua/offers/?qualification=1&education_base=40&university={uni_id}&course=1"

with webdriver.Chrome() as driver:
    driver.get(offers_url)
    driver.find_element(By.ID, "offers-search-button").click()
    time.sleep(2)

    offers = driver.find_elements(By.CLASS_NAME, "offer")
    offers_data = {
        'url': [],
        'budget': [],
        'contract': [],
        'enrolled': [],
        'speciality': [],
        'study-program': [],
        'ed-form': []
    }

    for i in range(len(offers)):
        offer = offers[i]

        offers_data['url'].append(offer.find_element(By.CLASS_NAME, "btn-success").get_attribute("href"))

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

        offers_data['speciality'].append(offer.find_element(By.CLASS_NAME, "badge-primary").text)
        offers_data['study-program'].append(offer.find_element(By.CLASS_NAME, "offer-study-programs").find_element(By.TAG_NAME, "dd").text)
        offers_data['ed-form'].append(offer.find_element(By.CLASS_NAME, "offer-education-form-name").find_element(By.TAG_NAME,"dd").text)

df = DataFrame(offers_data)
print(df)
print(offers_data)

df.sort_values(by='enrolled', ascending=False, inplace=True)

# offers_data.sort(key=lambda x: int(x['enrolled']), reverse=True)

# with open("./offers_data.csv", 'wt', encoding='utf-8') as f:
#     if offers_data:
#         print(','.join(offers_data[0].keys()), file=f)
#         for offer in offers_data:
#             print(','.join(offer.values()), file=f)

print(len(offers_data))

df.to_excel('offers_data.xlsx', sheet_name='sheet1', index=False)

#
#     uni = driver.find_element(By.CLASS_NAME, "university")
#     offer_ids = uni.get_attribute("data-ids").rstrip(',').split(",")
#     offer_urls = list(map(lambda s: "https://vstup.edbo.gov.ua/offer/" + s, offer_ids))
#
#     print(f"Offers: {len(offer_urls)}")
#
#     table = list()
#     for url in offer_urls[:5]:
#         driver.get(url)
#         time.sleep(2)
#
#         try:
#             budget_el = driver.find_element(By.CLASS_NAME, "stats-field-ob")
#             budget_value_el = budget_el.find_element(By.CLASS_NAME, "value")
#             budget = int(budget_value_el.text)
#         except NoSuchElementException:
#             budget = 0
#
#         try:
#             contract_el = driver.find_element(By.CLASS_NAME, "stats-field-oc")
#             contract_value_el = contract_el.find_element(By.CLASS_NAME, "value")
#             contract = int(contract_value_el.text)
#         except NoSuchElementException:
#             contract = 0
#
#         table.append((url, budget, contract, budget+contract))
#
# for i in table:
#     print(*i, sep=' ')
#
#

#
#
# l = [i.get('src') for i in soup.find_all('script') if i.get('src')]
#
# print(*l, sep='\n')
#
# for script in l:
#     if 'js.stripe.com' in script:
#         print(True)
#         break
# else:
#     print(False)