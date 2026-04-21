import unittest
from proj1 import *
#proj1.py should contain your data class and function definitions
#these do not contribute positivly to your grade. 
#but your grade will be lowered if they are missing

class TestRegionFunctions(unittest.TestCase):

    def setUp(self):
        self.rect = GlobeRect(lo_lat=0.0, hi_lat=10.0, west_long=-10.0, east_long=10.0)
        self.region = Region(rect=self.rect, name="Testland", terrain="other")
        self.rc = RegionCondition(region=self.region, year=2025, pop=100, ghg_rate=250.0)

        self.rc_zero_pop = RegionCondition(region=self.region, year=2025, pop=0, ghg_rate=250.0)

    def test_emissions_per_capita_normal(self):
        self.assertAlmostEqual(emissions_per_capita(self.rc), 2.5, places=4)

    def test_emissions_per_capita_zero_pop(self):
        self.assertAlmostEqual(emissions_per_capita(self.rc_zero_pop), 0.0, places=4)

    def test_area_normal(self):
        result = area(self.rect)
        self.assertTrue(result > 0)

    def test_area_zero(self):
        rect_zero = GlobeRect(10.0, 10.0, 30.0, 40.0)
        self.assertAlmostEqual(area(rect_zero), 0.0, places=4)

    def test_emissions_per_square_km_normal(self):
        result = emissions_per_square_km(self.rc)
        self.assertTrue(result >= 0)

    def test_emissions_per_square_km_zero_area(self):
        rect_zero = GlobeRect(10.0, 10.0, 30.0, 40.0)
        region_zero = Region(rect_zero, "Flat", "other")
        rc_zero_area = RegionCondition(region_zero, 2025, 1000, 5000.0)
        self.assertAlmostEqual(emissions_per_square_km(rc_zero_area), 0.0, places=4)

    def test_densest_simple(self):
        rc2 = RegionCondition(self.region, 2025, 2000, 5000.0)
        result = densest([self.rc, rc2])
        self.assertEqual(result, self.region.name)

    def test_densest_single(self):
        result = densest([self.rc])
        self.assertEqual(result, self.region.name)

    def test_project_condition_one_year(self):
        result = project_condition(self.rc, 1)
        self.assertEqual(result.year, 2026)

    def test_project_condition_zero_years(self):
        result = project_condition(self.rc, 0)
        self.assertEqual(result.year, self.rc.year)


if __name__ == '__main__':
    unittest.main()
