import unittest

from trip_planner import (
    add_packing_item,
    calculate_total_cost,
    remove_packing_item,
    split_cost,
)


class TestTripPlanner(unittest.TestCase):
    def test_calculate_total_cost(self):
        items = [("flight", 300), ("hotel", 200)]
        self.assertEqual(calculate_total_cost(items), 500)

    def test_calculate_total_cost_empty(self):
        self.assertEqual(calculate_total_cost([]), 0)

    def test_split_cost(self):
        self.assertEqual(split_cost(300, 3), 100)

    def test_split_cost_invalid_people(self):
        with self.assertRaises(ValueError):
            split_cost(300, 0)

    def test_add_packing_item(self):
        packing_list = ["sunscreen"]
        add_packing_item(packing_list, "hat")
        self.assertIn("hat", packing_list)

    def test_add_packing_item_no_duplicate(self):
        packing_list = ["sunscreen"]
        add_packing_item(packing_list, "sunscreen")
        self.assertEqual(packing_list.count("sunscreen"), 1)

    def test_remove_packing_item(self):
        packing_list = ["sunscreen", "hat"]
        remove_packing_item(packing_list, "hat")
        self.assertNotIn("hat", packing_list)

    def test_remove_packing_item_not_present(self):
        packing_list = ["sunscreen"]
        remove_packing_item(packing_list, "hat")
        self.assertEqual(packing_list, ["sunscreen"])


if __name__ == "__main__":
    unittest.main()
