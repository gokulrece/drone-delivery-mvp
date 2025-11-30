import math
from typing import Dict

def haversine_distance_km(a: Dict[str, float], b: Dict[str, float]) -> float:
    """
    Returns approximate distance in kilometers between two coordinates.
    a and b are dicts with 'lat' and 'lon' floats.
    """
    R = 6371.0
    lat1 = math.radians(a["lat"])
    lon1 = math.radians(a["lon"])
    lat2 = math.radians(b["lat"])
    lon2 = math.radians(b["lon"])

    dlat = lat2 - lat1
    dlon = lon2 - lon1
    aa = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(aa), math.sqrt(1-aa))
    return R * c
