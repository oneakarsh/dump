from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import json
import time

BASE_URL = "https://phonedb.net/index.php?m=device&s=specs&id="


def create_driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    
    # Uncomment for headless mode (no visible browser)
    # options.add_argument("--headless=new")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver


def fetch_phone_data(driver, device_id):
    url = BASE_URL + str(device_id)
    print(f"Fetching: {url}")

    driver.get(url)
    time.sleep(3)  # wait for page load

    soup = BeautifulSoup(driver.page_source, "html.parser")

    phone_data = {
        "device_id": device_id,
        "source": url
    }

    # Extract phone name
    title = soup.find("h1")
    if title:
        phone_data["phone_name"] = title.text.strip()

    # Extract specifications
    for row in soup.find_all("tr"):
        cols = row.find_all("td")
        if len(cols) == 2:
            key = cols[0].text.strip()
            value = cols[1].text.strip()
            phone_data[key] = value

    return phone_data


def save_to_json(data, filename="phones_data.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"\nSaved to {filename}")


def main():
    driver = create_driver()

    # ⚠️ Replace with REAL device IDs from website
    device_ids = ["12345"]

    all_data = []

    for device_id in device_ids:
        try:
            data = fetch_phone_data(driver, device_id)
            if data:
                all_data.append(data)
            time.sleep(2)
        except Exception as e:
            print("Error:", e)

    save_to_json(all_data)

    driver.quit()


if __name__ == "__main__":
    main()
