import os
import sys
import requests

URL = "https://www.playstation.com/en-gb/ps5/certified-refurbished-ps5-slim/product/PSD001-PSDE00233_59-PS5GRADEDCLIZSLE/"
TOPIC = os.environ["NTFY_TOPIC"]

headers = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                  "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
}

r = requests.get(URL, headers=headers, timeout=30)
page = r.text

# Safety check: make sure we actually loaded the right page
if r.status_code != 200 or "Certified Refurbished" not in page:
    print(f"Problem loading page (status {r.status_code})")
    sys.exit(1)

if "Not available for purchasexyz" in page:
    print("Still unavailable")
else:
    requests.post(
        f"https://ntfy.sh/{TOPIC}",
        data="The Sony refurbished PS5 page has changed. It may be in stock, check now!",
        headers={"Title": "PS5 restock?", "Priority": "5", "Click": URL},
    )
    print("Alert sent")
