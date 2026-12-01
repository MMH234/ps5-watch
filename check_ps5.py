import os
import sys
import time
import requests

URL = "https://www.playstation.com/en-gb/ps5/certified-refurbished-ps5-slim/product/PSD001-PSDE00233_59-PS5GRADEDCLIZSLE/"
TOPIC = os.environ["NTFY_TOPIC"]
CHECKS = 8
GAP_SECONDS = 30

headers = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                  "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
}

good_loads = 0

for i in range(CHECKS):
    try:
        r = requests.get(URL, headers=headers, timeout=30)
        page = r.text
        if r.status_code == 200 and "Certified Refurbished" in page:
            good_loads += 1
            if "Not available for purchasexyz" in page:
                print(f"Check {i + 1}: still unavailable")
            else:
                requests.post(
                    f"https://ntfy.sh/{TOPIC}",
                    data="The Sony refurbished PS5 page has changed. It may be in stock, check now!",
                    headers={"Title": "PS5 restock?", "Priority": "5", "Click": URL},
                )
                print("Alert sent")
                sys.exit(0)
        else:
            print(f"Check {i + 1}: problem loading page (status {r.status_code})")
    except Exception as e:
        print(f"Check {i + 1}: error {e}")
    if i < CHECKS - 1:
        time.sleep(GAP_SECONDS)

if good_loads == 0:
    print("Every check failed")
    sys.exit(1)
