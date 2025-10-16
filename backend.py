import requests

APIKEY = "6769964f6b046f4b882924d63b271deb"

def get_data(place, forecast_days=None):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={APIKEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        filtered_data = data["list"]
        nr_values = 8 * forecast_days
        filtered_data = filtered_data[:nr_values]
    else:
        filtered_data = None
    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Taipei", forecast_days=5))