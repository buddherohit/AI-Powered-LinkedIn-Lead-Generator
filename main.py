from login import create_driver, linkedin_login
from scraper import LinkedInScraper
import os


os.makedirs("output", exist_ok=True)


def main():

    driver = create_driver()

    try:

        linkedin_login(driver)

        scraper = LinkedInScraper(driver)

        scraper.search_profiles()

        scraper.scroll_results()

        scraper.extract_profiles()

        scraper.save_to_csv()

        input("Press ENTER to close browser...")

    except Exception as e:

        print("Error:", e)

    finally:

        driver.quit()


if __name__ == "__main__":
    main()