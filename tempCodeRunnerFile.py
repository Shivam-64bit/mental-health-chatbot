import folium
import pandas
data=pandas.read_csv("volcanoes.txt")
lat=list(data["LAT"])
lon=list(data["LON"])
map=folium.Map(location=[38.58,-99.09])
fg=folium.FeatureGroup(name="my map")
for lt,ln in zip(lat,lon):
    fg.add_child(folium.Marker(location=[lt,lon],popup="hlo i m mrker",icon=folium.Icon(color='green')))
    
map.add_child(fg)
map.save("Map1.html")