import folium
from IPython.display import display

map_center = [ 31.9686, -99.9018 ]
my_map = folium.Map( location=map_center, zoom_start=12 )

folium.Marker( location=[ 31.9686, -99.9018 ], popup='Texas', icon=folium.Icon(color='blue') )
display( my_map )