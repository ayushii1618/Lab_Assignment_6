import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def scrape_images(url):
    try:
        # fetch HTML content
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # raise error if request failed
    except Exception as e:
        print("Error fetching the webpage:", e)
        return []

    # parse HTML with lxml
    soup = BeautifulSoup(response.text, "lxml")

    # find all <img> tags
    images = soup.find_all("img")

    # extract src attributes, making them absolute URLs
    img_urls = []
    for img in images:
        src = img.get("src")
        if src:
            full_url = urljoin(url, src)  # handle relative URLs
            img_urls.append(full_url)

    return img_urls

if __name__ == "__main__":
    # 🔽 Change this URL to any site you want
    url = "https://www.python.org"
    image_urls = scrape_images(url)

    if image_urls:
        print("Found image URLs:")
        for img in image_urls:
            print(img)
    else:
        print("No images found on the page.")