import time
from selenium import webdriver
import undetected_chromedriver as uc
import os

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.chrome.options import Options

from selenium.webdriver.common.keys import Keys

chrome_options= Options()

chrome_options.add_argument("--incognito")


os.environ['PATH']+=r"C:/Drivers"

driver=uc.Chrome(options=chrome_options, version_main=144)
driver.maximize_window()

#go to netflix page
driver.get("https://www.netflix.com")


#login credentials
your_email="06viju@gmail.com"
your_password="@ndchill"


#login and password section
driver.find_element(By.NAME, "email").send_keys(your_email)
time.sleep(5)
driver.find_element(By.XPATH,"//button[contains(text(), 'Get Started')]").click()
time.sleep(5)


driver.find_element(By.NAME, "password").send_keys(your_password)
driver.find_element(By.XPATH,"//button[contains(text(), 'Sign In')]").click()
time.sleep(5)


#choose profile
driver.find_element(By.XPATH, "//span[contains(text(), 'Wish & War')]").click()


time.sleep(5) 


#netlfix homepage
#move to the Movies section
driver.find_element(By.XPATH, "//a[text()='Movies']").click()

time.sleep(3)

driver.find_element(By.XPATH, "//div[contains(@class, 'label') and contains(., 'Genres')]").click()


#move to Horror section in Movies
driver.find_element(By.LINK_TEXT, "Horror").click()

time.sleep(5)





# 1. Setup storage
movie_titles = set()
target_count = 40

print("Starting to collect titles...")

# 2. Loop until we hit the target
while len(movie_titles) < target_count:
    # Find all elements matching your snippet's class
    # We target the <a> tag because it contains the aria-label "Scary Movie"
    elements = driver.find_elements(By.CSS_SELECTOR, 'a.slider-refocus')
    print(elements)
    
    for el in elements:
        title = el.get_attribute("aria-label")
        if title and title not in movie_titles:
            movie_titles.add(title)
            print(f"Added: {title} (Total: {len(movie_titles)})")
        
        if len(movie_titles) >= target_count:
            break
            
    # Scroll down to load more movies
    driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
    
    # Wait for the Netflix lazy-loader to fetch new thumbnails
    time.sleep(2) 

# 3. Output results
print("\n--- Final Movie List ---")
for i, name in enumerate(list(movie_titles), 1):
    print(f"{i}. {name}")


import urllib.parse


# Encode your query to handle spaces and special characters safely
'''
for query in movie_titles:

    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded_query}"
    print(url)
    driver.get(url)
    time.sleep(5)

'''

#go to imdb homepage
    
driver.get('https://www.imdb.com')


#enter the movie one by one from the collection and fetch the imdb scores
for movie in movie_titles:

    driver.find_element(By.ID, 'suggestion-search').send_keys(movie)
    
    movie_suggested = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "sreact-autowhatever-navSuggestionSearch--item-0"))
    )
    movie_suggested.click()

    time.sleep(5)



