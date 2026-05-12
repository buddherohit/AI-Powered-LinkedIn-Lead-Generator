from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
from utils import scroll_page
from config import SEARCH_QUERY, MAX_PROFILES, OUTPUT_FILE


class LinkedInScraper:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.results = []

    def search_profiles(self):

        search_box = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[contains(@placeholder,'Search')]")
            )
        )

        search_box.clear()
        search_box.send_keys(SEARCH_QUERY)
        search_box.send_keys(Keys.RETURN)

        time.sleep(5)

        print("Search completed")

    def scroll_results(self):

        scroll_page(self.driver, scroll_count=8)

    def extract_profiles(self):

        cards = self.driver.find_elements(
            By.CLASS_NAME,
            "reusable-search__result-container"
        )

        print(f"Found {len(cards)} profile cards")

        count = 0

        for card in cards:

            if count >= MAX_PROFILES:
                break

            try:
                text = card.text.split("\n")

                name = text[0] if len(text) > 0 else "N/A"
                role = text[1] if len(text) > 1 else "N/A"
                location = text[2] if len(text) > 2 else "N/A"

                profile_url = "N/A"

                try:
                    link = card.find_element(By.TAG_NAME, "a")
                    profile_url = link.get_attribute("href")
                except:
                    pass

                self.results.append({
                    "Name": name,
                    "Role": role,
                    "Location": location,
                    "Profile URL": profile_url
                })

                count += 1

            except Exception as e:
                print("Error extracting profile:", e)

    def save_to_csv(self):

        df = pd.DataFrame(self.results)

        df.to_csv(OUTPUT_FILE, index=False)

        print(f"Saved {len(self.results)} profiles to CSV")