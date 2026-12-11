# Contribution Summary: Team 18

## Alec Frazier (bigal-14)

### Code
- **Main menu:** the main `while` loop, menu choice checking (`get_menu_choice`), and the pause after each option.
- **Order manager:** the Orders submenu and every order feature:
    - Add an order, with input checks for name, product, quantity, and due date (`get_customer`, `get_quantity`, `get_due_date`). The product is checked against the recipes with Isaac's `pick_product`.
    - Order IDs (`next_order_id`)
    - View all orders, sorted by due date (`view_order`, `print_order_table`)
    - Search by customer name (`search_order`)
    - Update quantity, due date, or picked-up status (`update_order`, `pick_order`)
    - Cancel an order with a confirmation step (`cancel_order`)
- **Bake list:** totals batches per product for all pending orders, sorted by the earliest due date (`show_bake_list`).
- **Shortage check fixes:** fixed a crash when two pending orders had the same product, fixed fractional amounts being rounded down to 0, and stopped crashes when the inventory or recipe file is missing or broken (`check_shortages`).
- **Low-stock alerts:** added `show_low_stock`, which runs after the shortage check and after baking.
- **Products from recipes:** Add Order now checks products against the recipes file instead of a fixed list.

### Tests
- Wrote and ran tests #1 to #66 and #101 to #117 in `test_log.md`: main menu, Orders menu, add, view, search, update, cancel, bake list, shortage check, low stock, products from recipes, missing and broken files, and save and restart.
- Covered normal, invalid, boundary, empty data, missing files, and bad file cases. 
- Found and fixed 6 bugs, each logged as a Fail with a passing Retest:
    - TypeError in `pick_order` from a missing `()` after `.strip` (#41 to #43)
    - Indentation bug that printed the wrong update message (#42 to #43)
    - KeyError in the bake list from a misplaced bracket (#61 to #62)
    - Shortage check crash with two orders of the same product (#105 to #106)
    - Shortage check rounding 0.5 down to 0 (#107 to #108)
    - Shortage check crashes with a missing inventory file or broken recipe file (#112 to #115)

### Documentation
- `README.md`: purpose, team, features, how to run and use the app, files, and known limitations.
- Comments explaining the input checks, sorting, and bake list logic in `main.py`.
- Helped write the project proposal.
- `contribution_summary.md`, and section headings in `main.py` showing who wrote each part.

### Review work
- Reviewed and merged PR #22 (Isaac: inventory, recipes, mark as baked).

### Pull requests
| Pull request | What it added |
| --- | --- |
| PR #10: Add main menu and test log | Main menu with placeholder functions, main menu tests |
| PR #16: Order manager | Add, view, search, update, and cancel orders, with tests |
| PR #17: Bake list | Bake list totals by product, sorted by due date, with tests |
| PR #23: Fixes on some functions | Shortage check fixes, low-stock alerts, products from recipes |
| PR #24: docs | README, contribution summary |
| PR #25: more-tests | Tests #101 to #117, updated contribution summary |

### Commits
| Commit | Date | Message |
| --- | --- | --- |
| 7c88785 | Dec 7 | Add main menu and test log |
| f7a60c9 | Dec 7 | Add order input with validation and tests |
| 8e7c725 | Dec 8 | Add view orders sorted by due date |
| bc59bd3 | Dec 8 | Add search by customer |
| d59b946 | Dec 8 | Add update order (not tested yet) |
| 93891d8 | Dec 8 | Update order with test log this time |
| da2454a | Dec 8 | Add cancel order and tests |
| ad282a4 | Dec 8 | Add bake list with totals and sorting |
| 20514df | Dec 8 | some fixes (cleaned up messages and comments) |
| 9f57f18 | Dec 10 | Update main.py (shortage fixes, low-stock alerts, products from recipes) |
| 752681e | Dec 10 | README, contribution summary |

## Isaac Kirby (ikirby29)

### Code
- **Inventory:** view, add, update (set amount, restock, change low-stock level), and remove ingredients. Blocks removing an ingredient a recipe still uses (`manage_inventory` and its helpers).
- **Recipes:** view a recipe, add or change an ingredient, and remove an ingredient (`manage_recipes` and its helpers). Wrote `pick_product`, which Add Order now uses.
- **Mark order as baked:** checks every ingredient first, then subtracts them all only if there's enough (`mark_order_baked`).
- **Sample data:** starting inventory amounts and low-stock levels in `InventoryData.JSON`.
 
### Tests
- Wrote and ran tests #67 to #100 in `test_log.md`: inventory, recipes, and mark as baked.
- Covered normal, invalid, boundary, and empty data cases, including baking with exactly enough stock (stock goes to 0) and a save-and-restart test confirming baked orders and lowered inventory are restored.
- Fixed the formatting of row #22 in the test log.
 
### Documentation
- Comments explaining the inventory, recipe, and baking logic in `main.py`.
 
### Review work
- Reviewed and merged PR #10 (Alec: main menu).
- Reviewed and merged PR #23 (Alec: shortage fixes and low-stock alerts).
- Reviewed and merged PR #24 (Alec: README and contribution summary).
 
### Pull requests
| Pull request | What it added |
| --- | --- |
| PR #22: recipes-and-baking | Inventory, recipes, mark as baked, starting inventory |
 
### Commits
| Commit | Date | Message |
| --- | --- | --- |
| 23cb6a4 | Dec 9 | Add, view, add, update, and remove inventory (first version, inventory branch) |
| 5bb607f | Dec 10 | Add inventory view, add, update, and remove. |
| c6646ae | Dec 10 | Add recipes menu and mark order as baked. |
| e23fbb5 | Dec 10 | Add starting inventory amounts and low-stock levels. |
| d93c5fb | Dec 10 | Fix formatting and add new test cases in test_log.md |
| 32ae927 | Dec 10 | Updated Isaac contribution section |

## Joseph Jensen (Jensenjs35)

### Code
- **Saving and loading:** `save_data` and `load_data`, which save orders, inventory, and recipes to JSON files and load them at startup, with an error message if a file is missing or broken.
- **Shortage check:** the first version of `check_shortages`.
- **Data files:** created `OrdersData.JSON`, `InventoryData.JSON`, and `RecipesData.JSON`, including all 5 recipes.
 
### Tests
-Wrote and ran tests #101 to #129 in test_log.md: saving and loading, the shortage check, and low-stock alerts.
Covered normal, invalid, boundary, empty data, and persistence cases.
-Found 4 bugs, each logged as a Fail:
-Orders and recipe changes are lost if the app is closed before exiting (#103, #104)
-Add Order crashes when OrdersData.JSON holds {} instead of a list (#107)
-KeyError in show_low_stock when an ingredient has no "low" level (#129)
 
### Documentation
-Comments explaining the saving, loading, and shortage check logic in main.py.

### Review work
- Reviewed and merged PR #17 (Alec: bake list and order manager).
 
### Pull requests
| Pull request | What it added |
| --- | --- |
| PR #18, #19, #21 | Saving, loading, and the shortage check (from his codespace). PR #20 was closed without merging. |
 
### Commits
| Commit | Date | Message |
| --- | --- | --- |
| 7ce0ede | Dec 8 | Add files via upload (InventoryData.JSON and RecipesData.JSON) |
| 2fee788 | Dec 8 | Add files via upload (OrdersData.JSON) |
| f6f8862 | Dec 9 | Pending changes exported from your codespace (save_data and load_data) |
| 204809c | Dec 9 | Pending changes exported from your codespace (shortage check) |
| 09735ec | Dec 10 | Pending changes exported from your codespace (shortage check) |
