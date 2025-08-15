from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="my_user_agent")

city ="NASHIK"
country ="INDIA"

loc = geolocator.geocode(city+','+ country)

a=loc.latitude
b=loc.longitude

print(a)
print(b)
# print("latitude is :-" ,loc.latitude,"\nlongtitude is:-" ,loc.longitude)


