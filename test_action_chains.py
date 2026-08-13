from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_google():
    chrome_options = Options()
    chrome_options.add_argument("--start-headless")
    driver = webdriver.Chrome(options=chrome_options)

    driver.get("https://www.google.com")
    website_title = driver.title
    assert driver.title == "Google"
    print(f"Title is {website_title}")
        