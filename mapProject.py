import folium
import pandas
data=pandas.read_csv("Volcanoes.txt")
lat = list(data["Latitude"])
lon = list(data["Longitude"])
elev=list(data["Elevation"])
def color_producer(elevation):
    if elevation<1000:
        return 'green'
    elif 1000<=elevation<3000:
        return 'orange'
    else:
        return 'red'





map=folium.Map(location=[38.58,-99.09])
fg=folium.FeatureGroup(name="my Map")
for lt,ln,el in zip(lat,lon,elev):
    fg.add_child(folium.Marker(location=[lt,ln],popup=str(el)+" m",icon=folium.Icon(color=color_producer(el))))
fg.add_child(folium.GeoJson(
    data=open('world.json', 'r', encoding='utf-8-sig').read(),
    style_function=lambda x: {
        'fillColor': 'yellow' if x['properties']['POP2005'] < 1000000 else 'green'
    }
))
map.add_child(fg)
map.save("Map1.html")