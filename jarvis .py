import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Chrome browser open
driver = webdriver.Chrome()
driver.get("https://www.youtube.com")

time.sleep(3)  # Page load hone ke liye thoda wait

while True:
    query = input("Search YouTube for (exit likhkar band karein): ")

    if query.lower() == "exit":
        break

    try:
        # Search box find karo
        search_box = driver.find_element(By.NAME, "search_query")
        search_box.clear()
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)

        time.sleep(3)  # Search result load hone ke liye wait

        # First video par click karo
        first_video = driver.find_element(By.XPATH, '(//*[@id="video-title"])[1]')
        first_video.click()

        time.sleep(5)

    except Exception as e:
        print("Video play nahi ho pa rahi hai. Kripya search query sahi se likhein.")
        print("Error:", e)

driver.quit()


