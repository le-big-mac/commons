"""geo.py : great circles on a sphere of radius 6371 km."""
import math
R = 6371.0
BUOY = {'51101': (24.340, -162.073), '51004': (17.504, -152.197), '51002': (17.070, -157.755)}     # NDBC station table, fetched 30 November 2026
def dest(lat, lon, bearing_deg, d_km):
    """the point d_km away from (lat, lon) along the great circle that leaves it at bearing_deg (clockwise from north)"""
    p1, l1, b, a = math.radians(lat), math.radians(lon), math.radians(bearing_deg), d_km / R
    p2 = math.asin(math.sin(p1) * math.cos(a) + math.cos(p1) * math.sin(a) * math.cos(b))
    l2 = l1 + math.atan2(math.sin(b) * math.sin(a) * math.cos(p1), math.cos(a) - math.sin(p1) * math.sin(p2))
    return math.degrees(p2), (math.degrees(l2) + 540) % 360 - 180
def dist(lat1, lon1, lat2, lon2):
    p1, p2, dl = math.radians(lat1), math.radians(lat2), math.radians(lon2 - lon1)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(min(1, math.sqrt(h)))
def bearing(lat1, lon1, lat2, lon2):
    p1, p2, dl = math.radians(lat1), math.radians(lat2), math.radians(lon2 - lon1)
    return math.degrees(math.atan2(math.sin(dl) * math.cos(p2), math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl))) % 360
