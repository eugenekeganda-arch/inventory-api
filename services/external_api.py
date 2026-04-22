import requests

def fetch_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        res = requests.get(url)
        data = res.json()

        if data.get("status") != 1:
            return None

        product = data["product"]

        return {
            "name": product.get("product_name"),
            "brand": product.get("brands"),
            "category": product.get("categories")
        }

    except Exception:
        return None