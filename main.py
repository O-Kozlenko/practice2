import requests
import pandas as pd
import json
import matplotlib.pyplot as plt
from numpy.ma.extras import median

response = requests.get("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson")
data = response.json()

numb=0
my_list = []

for i in data['features']:
    ROW = {
        "Place": i["properties"]["place"],
        "Magnitude": i["properties"]["mag"],
        "time": i["properties"]["time"],
        "depth": i["geometry"]["coordinates"][2],
    }
    my_list.append(ROW)

DF = pd.DataFrame(my_list)



DF["time"]=pd.to_datetime(DF["time"],unit='ms')
filtered_DF = DF[DF["Magnitude"] > 3.0]
nlarg = filtered_DF.nlargest(5,"Magnitude")
MID = DF["Magnitude"].min()
MAX = DF["Magnitude"].max()
MEDIAN = DF["Magnitude"].median()
correlation = DF["Magnitude"].corr(DF["depth"])


with open("API.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

plt.hist(DF["Magnitude"], bins = 20, color='skyblue', edgecolor='black')
plt.title("Histogram of Magnitude")
plt.xlabel("Magnitude")
plt.ylabel("Frequency")
plt.show()

plt.scatter(DF["depth"],DF["Magnitude"], color='skyblue', edgecolor='black')
plt.title("Scatter of Depth")
plt.xlabel("Depth")
plt.ylabel("Magnitude")
plt.show()

enlarg = DF.nlargest(5,"Magnitude")

plt.barh(enlarg["Place"],enlarg["Magnitude"], color='skyblue', edgecolor='black')
plt.title("Largest Bar amount")
plt.xlabel("Magnitude")
plt.ylabel("Place")
plt.show()

BIGGEST = DF[DF["Magnitude"] >=7]
mag_counts = BIGGEST["Magnitude"].value_counts().sort_index(ascending=False)

print("Mid:",MID,"Median:",MEDIAN,"Max:",MAX)
print("Correlation:",correlation)
print(nlarg[["Place","time","Magnitude"]])
print("Найсильніші землетруси відбуваються на найбільшій глибині, correlation:",correlation)
print("Найчастіша магнітуда:",MEDIAN)
print("Чим сильніше магнітуда тим її меньше, кількість найбільших магнітуд:",mag_counts)
