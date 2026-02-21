from geopy.distance import geodesic

def cal_distance(pickup_coords, drop_coords):
    return round(geodesic(pickup_coords, drop_coords).km, 2)

