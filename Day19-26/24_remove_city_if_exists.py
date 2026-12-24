cities = ["London", "Tokyo", "Paris", "Toronto"]
city_to_remove = "Paris"

if city_to_remove in cities:
    cities.remove(city_to_remove)
    print(city_to_remove, "was removed.")
else:
    print(city_to_remove, "was not found.")

print(cities)
