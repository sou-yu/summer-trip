"""Simple utilities for planning a summer trip budget and packing list."""


def calculate_total_cost(items):
    """Return the total cost of a list of (name, price) tuples."""
    return sum(price for _, price in items)


def split_cost(total, people):
    """Split a total cost evenly among a number of people."""
    if people <= 0:
        raise ValueError("people must be greater than 0")
    return total / people


def add_packing_item(packing_list, item):
    """Add an item to a packing list, avoiding duplicates."""
    if item not in packing_list:
        packing_list.append(item)
    return packing_list


def remove_packing_item(packing_list, item):
    """Remove an item from a packing list if present."""
    if item in packing_list:
        packing_list.remove(item)
    return packing_list
