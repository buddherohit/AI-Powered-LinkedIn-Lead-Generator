import time
from config import SCROLL_PAUSE


def scroll_page(driver, scroll_count=5):

    for _ in range(scroll_count):

        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(SCROLL_PAUSE)
