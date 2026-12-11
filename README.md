# Small Business Order and Ingredient Tracker

A terminal app that helps a small bakery keep track of orders and ingredients. It stores every order in one place, shows what needs to be baked, and checks whether there are enough ingredients before the baker starts.

## Team 18

| Member | GitHub | Main Responsibility |  
| --- | --- | --- |
| Alec Frazier | bigal-14 | Main menu, order manager, bake list, README |
| Isaac Kirby | ikirby29 | Inventory, recipes, mark order as baked, sample data |
| Joseph Jensen | Jensenjs35 | Shortage check, low-stock alerts, saving and loading files, test log |

## Approved Features

1. **Order manager:** add, view, search by customer, update, and cancel orders.
2. **Bake list:** totals how many batches of each product are needed for all pending orders, sorted by the earliest due date.
3. **Ingredient inventory and recipes:** add, update, and remove ingredients. Each product has a recipe for one batch. Marking an order as baked subtracts its ingredients.
4. **Shortage check and low-stock alerts:** compares what pending orders need to what is in stock and lists anything that is short. Warns when an ingredient is at or below its low-stock level.

## Requirements

- Python 3.14 (tested). No extra packages are needed.

## How to run

- Open a terminal in this folder and run:

```
python main.py
```

On some computers the command may be `py main.py` or `python3 main.py`.

## How to use it

The main menu gives you 7 options. Type a number then press enter.

| Option | What it does |
| --- | --- |
| 1. Orders | Opens the order menu: add, view, search, update or cancel an order |
| 2. Mark order as baked | Marks an order as baked, subtracts its ingredients, and warns about any running low |
| 3. Bake list | Shows how many batches of each product to bake, most urgent first |
| 4. Inventory | Add, update, or remove ingredients |
| 5. Recipes | Set what each product uses per batch |
| 6. Shortage check | Lists ingredients you don't have enough of for pending orders, then warns about any running low |
| 7. Save and exit | Saves everything and closes the app |

**Order rules:**
- Quantity means batches (for example, 1 batch = 1 dozen cookies or 1 pan of brownies).
- Due dates use the format YYYY-MM-DD like 2026-12-31.
- Products come from the recipes: brownies, cake, chocolate chip, muffins, sugar.
- Each order is "pending", then "baked", then "picked up".
- Only pending orders can have their quantity or date changed, or be canceled.
- Only baked orders can be marked as picked up.

## Files

| File | What it is |
| --- | --- |
| `main.py` | The whole program |
| `test_log.md` | Every test we ran: input, expected result, actual result, and pass/fail |
| `README.md` | This file |
| `contribution_summary.md` | What each team member built, tested, and reviewed |
| `OrdersData.JSON` | Saved orders as a list |
| `InventoryData.JSON` | Saved ingredients with their amount, unit, and low-stock level |
| `RecipesData.JSON` | What each product uses per batch |

## Known limitations
- If the order with the highest ID is canceled, the next new order can reuse that ID number.
- The date check makes sure the format, month, and day are in range, but it doesn't catch impossible dates like 2027-02-31.
- Each ingredient uses one unit (for example, flour is always in grams). There are no unit conversions.
- If a data file is missing or broken, the app starts with that data empty. Saving on exit then overwrites the broken file.
- The app runs in the terminal only and tracks one business at a time.
- Picked-up orders stay in the order list. There's not a way to remove old orders.