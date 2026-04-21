#complete your tasks in this file
import sys
import unittest
import math
from typing import *
from dataclasses import dataclass

sys.setrecursionlimit(10**6)

@dataclass(frozen=True)
class GlobeRect:
    lo_lat: float
    hi_lat: float
    west_long: float
    east_long: float

@dataclass(frozen=True)
class Region:
    rect: GlobeRect
    name: str
    terrain: str

@dataclass(frozen=True)
class RegionCondition:
    region: Region
    year: int
    pop: int
    ghg_rate: float

gr1 = GlobeRect(40.5, 41.0, -74.3, -73.7)
r1 = Region(gr1, "New York City", "other")
rc1 = RegionCondition(r1, 2020, 8000000, 3000000.0)

gr2 = GlobeRect(35.5, 35.8, 139.5, 139.9)
r2 = Region(gr2, "Tokyo", "other")
rc2 = RegionCondition(r2, 2020, 14000000, 4000000.0)

gr3 = GlobeRect(-5.0, 5.0, -150.0, -130.0)
r3 = Region(gr3, "Central Pacific", "ocean")
rc3 = RegionCondition(r3, 2020, 0, 0.0)

gr4 = GlobeRect(35.1, 35.5, -120.8, -120.3)
r4 = Region(gr4, "Central Coast Region", "other")
rc4 = RegionCondition(r4, 2020, 50000, 20000.0)

region_conditions = [rc1, rc2, rc3, rc4]

def emissions_per_capita(rc: RegionCondition) -> float:
    "Returns the co2 equivalent emitted per person per year for a given region. Returns 0 if population is 0"
    if rc.pop == 0:
        return 0.0
    return (rc.ghg_rate / rc.pop)

def area(gr: GlobeRect) -> float:
    "returns the estimated surface area of a globe rectangle"
    radius = 6378.1
    west = math.radians(gr.west_long)
    east = math.radians(gr.east_long)
    low = math.radians(gr.lo_lat)
    high = math.radians(gr.hi_lat)

    width_longitude = east - west
    if width_longitude <  0:
        width_longitude = width_longitude + 2 * math.pi
    a = (radius**2) * abs(width_longitude) * abs(math.sin(high) - math.sin(low))
    return a

def emissions_per_square_km(rc: RegionCondition) -> float:
    "Returns emissions per square kilometer for a region"
    gr = rc.region.rect
    region_area = area(gr)

    if region_area == 0:
        return 0.0
    emission_square = rc.ghg_rate / region_area
    return emission_square

def densest_helper(rc_list: list[RegionCondition]) -> RegionCondition:
    "helps the main function in returning the name of region with highest pop density"
    if len(rc_list) == 1:
        return rc_list[0]
    densest_rest = densest_helper(rc_list[1:])
    first = rc_list[0]
    first_density = first.pop / area(first.region.rect)
    rest_density = densest_rest.pop / area(densest_rest.region.rect)
    if first_density >= rest_density:
        return first
    else:
        return densest_rest

def densest(rc_list: list[RegionCondition]) -> str:
    "returns the name of region with highest pop density"
    return densest_helper(rc_list).region.name


def project_condition(rc: RegionCondition, years: int) -> RegionCondition:
    "Returns a new RegionCondition projected forward by a given number of years"
    terrain = rc.region.terrain
    if terrain == "ocean":
        rate = 0.0001
    elif terrain == "mountains":
        rate = 0.0005
    elif terrain == "forest":
        rate = -0.00001
    else:
        rate = 0.0003
    new_pop = rc.pop * ((1+rate) ** years)

    if rc.pop == 0:
        new_ghg = 0.0
    else:
        new_ghg = rc.ghg_rate * (new_pop / rc.pop)
    return RegionCondition(region=rc.region, year=rc.year + years, pop = int(new_pop), ghg_rate = new_ghg)

