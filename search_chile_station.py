import csv
from math import radians, cos, sin, sqrt, atan2

filename = "ChileStationList_LatLonHgtYears.csv"

def haversine(lat1, lon1, lat2, lon2):
    # Earth radius in kilometers
    R = 6371.0
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

target_lat = -34.17222
target_lon = -70.77611

stations = []
with open(filename, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        try:
            lat = float(row.get('lat', 0))
            lon = float(row.get('lon', 0))
            distance = haversine(target_lat, target_lon, lat, lon)
            stations.append((distance, row))
        except (ValueError, TypeError):
            continue

stations.sort(key=lambda x: x[0])
for dist, station in stations[:5]:  # Show 5 closest stations
    print(f"Distance: {dist:.2f} km, Station: {station}")

"""with open(filename, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        try:
            nyears = int(row.get('nyears', 0))
            if nyears > 10:
                print(row)
        except ValueError:
            continue"""