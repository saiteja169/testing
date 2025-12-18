import requests

sd = input("enter start date ")
ed = input("enter end date ")
mg = input("magnitude ")

url = (
    f"https://earthquake.usgs.gov/fdsnws/event/1/query"
    f"?format=geojson&starttime={sd}&endtime={ed}&minmagnitude={mg}"
)

res = requests.get(url)
res.raise_for_status()
data = res.json()
features = data.get('features', [])
for feature in features:
    props = feature.get('properties', {})
    print(props.get('mag'), props.get('place'))
