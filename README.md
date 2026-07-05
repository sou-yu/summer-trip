# Summer Trip Planner

A tiny Python toolkit for planning a summer trip: track costs, split the
bill with friends, and manage a packing list.

## Features

- Calculate the total cost of your trip
- Split the total cost evenly between friends
- Add and remove items from a packing list

## Usage

```python
from trip_planner import calculate_total_cost, split_cost, add_packing_item

items = [("flight", 300), ("hotel", 200)]
total = calculate_total_cost(items)
per_person = split_cost(total, 2)

packing_list = []
add_packing_item(packing_list, "sunscreen")
```

## Running tests

```
python -m unittest test_trip_planner.py
```
