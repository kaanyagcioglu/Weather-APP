import requests

city = input("enter city name:")
url = f"https://wttr.in/{city}?format=3"
weather = requests.get(url).text
print("🌎" , weather)
