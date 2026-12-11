# Test Log: Small Business Order and Ingredient Tracker

Team 18: Alec Frazier, Isaac Kirby, Joseph Jensen

## Tests

| # | Type | Feature | Input | Expected Result | Actual Result | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Normal | Main Menu | `3` | "Bake list: coming soon!" then "Press Enter to go back to the menu..." | "Bake list: coming soon!" then "Press Enter to go back to the menu..." | Pass |
| 2 | Normal | Main Menu | Press Enter at the pause | Menu shows back up | Menu shows back up | Pass |
| 3 | Invalid | Main Menu | `9` | "Please pick 1-7"; menu shows again | "Please pick 1-7"; menu shows again | Pass |
| 4 | Invalid | Main Menu | `abc` | "Please pick 1-7"; menu shows again | "Please pick 1-7"; menu shows again | Pass |
| 5 | Invalid | Main Menu | Just press Enter | "Please pick 1-7"; menu shows again | "Please pick 1-7"; menu shows again | Pass |
| 6 | Invalid | Main Menu | `-1` | "Please pick 1-7"; menu shows again | "Please pick 1-7"; menu shows again | Pass |
| 7 | Boundary | Main Menu | `0` | "Please pick 1-7"; menu shows again | "Please pick 1-7"; menu shows again | Pass |
| 8 | Boundary | Main Menu | `1` | "Orders: coming soon!" then "Press Enter to go back to the menu..." | "Orders: coming soon!" then "Press Enter to go back to the menu..." | Pass |
| 9 | Boundary | Main Menu | `7` | "Saving: coming soon!" then "Goodbye!"; app closes, no pause | "Saving: coming soon!" then "Goodbye!"; app closes, no pause | Pass |
| 10 | Boundary | Main Menu | `8` | "Please pick 1-7"; menu shows again | "Please pick 1-7"; menu shows again | Pass |
| 11 | Normal | Orders Menu | `6` | Back to the main menu | "Press Enter to go back to the menu..." then the main menu shows | Pass |
| 12 | Invalid | Orders Menu | `abc` | "Please pick 1-6"; Orders menu shows again | "Please pick 1-6"; Orders menu shows again | Pass |
| 13 | Boundary | Orders Menu | `7` | "Please pick 1-6"; Orders menu shows again | "Please pick 1-6"; Orders menu shows again | Pass |
| 14 | Normal | Add Order | Sam, chocolate chip, 2, 2026-12-12 | "Order #1 added for Sam." | "Order #1 added for Sam." | Pass |
| 15 | Normal | Add Order | Lee, brownies, 1, 2026-12-10 | "Order #2 added for Lee." | "Order #2 added for Lee." | Pass |
| 16 | Normal | Add Order | Product: "Chocolate Chip" | Accepted as chocolate chip | Accepted as chocolate chip | Pass |
| 17 | Invalid | Add Order | Blank name (just Enter) | "Name can't be blank"; asks again | "Name can't be blank"; asks again | Pass |
| 18 | Invalid | Add Order | Product: `CC` | "Unknown product. Choose from: chocolate chip, sugar, brownies, muffins, cake"; asks again | "Unknown product. Choose from: chocolate chip, sugar, brownies, muffins, cake"; asks again | Pass |
| 19 | Invalid | Add Order | Quantity: `two` | "Please enter a whole number"; asks again | "Please enter a whole number"; asks again | Pass |
| 20 | Invalid | Add Order | Quantity: `-3` | "Quantity must be more than 0."; asks again | "Quantity must be more than 0."; asks again | Pass |
| 21 | Boundary | Add Order | Quantity: 0 | "Quantity must be more than 0."; asks again | "Quantity must be more than 0."; asks again | Pass |
| 22 | Boundary | Add Order | Quantity: `1` | Accepted; asks for due date | Accepted; asks for due date | Pass |
| 23 | Invalid | Add Order | Due date: `12/5` | "Use YYYY-MM-DD"; asks again | "Use YYYY-MM-DD"; asks again | Pass |
| 24 | Invalid | Add Order | Due date: `2026-13-01` | "Use YYYY-MM-DD"; asks again | "Use YYYY-MM-DD"; asks again | Pass |
| 25 | Boundary | Add Order | Due date: `2026-12-31` | Accepted | Accepted | Pass |
| 26 | Boundary | Add Order | Due date: `2026-12-32` | "Use YYYY-MM-DD"; asks again | "Use YYYY-MM-DD"; asks again | Pass |
| 27 | Empty data | View Orders | No orders; pick 1 (Orders), then 2 (View) | "No orders yet." | "No orders yet." | Pass |
| 28 | Normal | View Orders | Add Sam, chocolate chip, 2, 2026-12-12, then view | Table with headers; Sam's order shows with status "pending" | Table with headers; Sam's order shows with status "pending" | Pass |
| 29 | Normal | View Orders | Add Lee, brownies, 1, 2026-12-10, then view | Both orders show; Lee (12-10) is listed before Sam (12-12) | Both orders show; Lee (12-10) is listed before Sam (12-12) | Pass |
| 30 | Boundary | View Orders | Add Max, sugar, 3, 2026-12-10 (same date as Lee), then view | All 3 orders show; Lee and Max both appear before Sam | All 3 orders show; Lee and Max both appear before Sam | Pass |
| 31 | Normal | View Orders | Look at the table | Columns line up, even with "chocolate chip" | Columns line up, even with "chocolate chip" | Pass |
| 32 | Normal | View Orders | After viewing | Orders menu shows again | Orders menu shows again | Pass |
| 33 | Empty data | Search | No orders; pick Search | "No orders yet." | "No orders yet." | Pass |
| 34 | Normal | Search | Add 2 orders for Sam; search: sam | Both Sam orders show; muffins (12-09) before chocolate chip (12-12) | Both Sam orders show; muffins (12-09) before chocolate chip (12-12) | Pass |
| 35 | Normal | Search | Search: SAM | Both Sam orders show; muffins (12-09) before chocolate chip (12-12) | Both Sam orders show; muffins (12-09) before chocolate chip (12-12) | Pass |
| 36 | Normal | Search | Order for Lee exists; search: le | Lee's order shows (part of a name works) | Lee's order shows | Pass |
| 37 | Invalid | Search | Search: just press Enter | "Name can't be blank"; asks again | "Name can't be blank"; asks again | Pass |
| 38 | Normal | Search | Search: Bob (no Bob orders) | "No orders found for 'bob'." | "No orders found for 'bob'." | Pass |
| 39 | Retest | View Orders | View orders after moving the table into print_order_table | All 3 orders in a table, sorted by due date | All 3 orders in a table, sorted by due date | Pass |
| 40 | Empty data | Update Order | No orders; pick Update | "No orders yet." | "No orders yet." | Pass |
| 41 | Normal | Update Order | ID 1, option 1, quantity 5, then View | "Order #1 quantity updated."; View shows Qty 5 | Crashed: TypeError in pick_order (missing `()` after `.strip`) | Fail |
| 42 | Retest | Update Order | Same as #41, after fixing `.strip()` | "Order #1 quantity updated."; View shows Qty 5 | Printed "Order #1 quantity updated." and "Order # 1 due date updated." (indentation bug) | Fail |
| 43 | Retest | Update Order | Same as #41, after fixing indentation and the extra space | "Order #1 quantity updated."; View shows Qty 5 | "Order #1 quantity updated."; View shows Qty 5 | Pass |
| 44 | Normal | Update Order | ID 1, option 2, date 2026-12-20, then View | "Order #1 due date updated."; View shows 2026-12-20 | "Order #1 due date updated."; View shows 2026-12-20 | Pass |
| 45 | Invalid | Update Order | ID: abc | "Please enter a number."; back to Orders menu | "Please enter a number."; back to Orders menu | Pass |
| 46 | Invalid | Update Order | ID: 9 | "No order with ID 9."; back to Orders menu | "No order with ID 9."; back to Orders menu | Pass |
| 47 | Boundary | Update Order | ID 1, option 1, quantity 0 | "Quantity must be more than 0."; asks again | "Quantity must be more than 0."; asks again | Pass |
| 48 | Invalid | Update Order | ID 1, option 2, date 12/5 | "Use YYYY-MM-DD"; asks again | "Use YYYY-MM-DD"; asks again | Pass |
| 49 | Normal | Update Order | ID 1, option 3 (order is pending) | "Only baked orders can be picked up." | "Only baked orders can be picked up." | Pass |
| 50 | Normal | Update Order | ID 1, option 4 | Back to Orders menu, nothing changed | Back to Orders menu, nothing changed | Pass |
| 51 | Invalid | Update Order | ID 1, option 7 | "Please pick 1-4"; back to Orders menu | "Please pick 1-4"; back to Orders menu | Pass |
| 52 | Empty data | Cancel Order | No orders; pick Cancel | "No orders yet." | "Cancel: coming soon!" (file not saved yet) | Fail |
| 53 | Retest | Cancel Order | No orders; pick Cancel, after saving | "No orders yet." | "No orders yet." | Pass |
| 54 | Normal | Cancel Order | ID 1, answer n | "Nothing was canceled."; order #1 still in View | "Nothing was canceled."; order #1 still in View | Pass |
| 55 | Normal | Cancel Order | ID 1, answer y, then View | "Order #1 canceled."; only Lee's order shows | "Order #1 canceled."; only Lee's order shows | Pass |
| 56 | Normal | Cancel Order | ID 2, answer Y (capital), then View | "Order #2 canceled."; "No orders yet." in View | "Order #2 canceled."; "No orders yet." in View | Pass |
| 57 | Invalid | Cancel Order | ID: abc | "Please enter a number."; back to Orders menu | "Please enter a number."; back to Orders menu | Pass |
| 58 | Invalid | Cancel Order | ID: 9 | "No order with ID 9."; back to Orders menu | "No order with ID 9."; back to Orders menu | Pass |
| 59 | Normal | Add Order (after cancel) | Add Sam (#1) and Lee (#2), cancel #1, add a new order | New order is #3 | New order is #3 | Pass |
| 60 | Empty data | Bake List | No orders; pick 3 | "No pending orders." | "No pending orders." | Pass |
| 61 | Normal | Bake List | Add Sam, chocolate chip, 2, 2026-12-12; pick 3 | chocolate chip, 2 batches, 2026-12-12 | Crashed: KeyError (misplaced bracket on the totals line) | Fail |
| 62 | Retest | Bake List | Same as #61, after fixing the bracket | chocolate chip, 2 batches, 2026-12-12 | chocolate chip, 2 batches, 2026-12-12 | Pass |
| 63 | Normal | Bake List | Add Max, chocolate chip, 3, 2026-12-09; pick 3 | chocolate chip, 5 batches, earliest 2026-12-09 (both orders added together) | chocolate chip, 5 batches, earliest 2026-12-09 (both orders added together) | Pass |
| 64 | Normal | Bake List | Add Lee, brownies, 1, 2026-12-10; pick 3 | chocolate chip (12-09) listed first, then brownies (12-10) | chocolate chip (12-09) listed first, then brownies (12-10) | Pass |
| 65 | Normal | Bake List | Cancel Max's order; pick 3 | brownies (12-10) first, then chocolate chip, 2 batches, 2026-12-12 | brownies (12-10) first, then chocolate chip, 2 batches, 2026-12-12 | Pass |
| 66 | Normal | Bake List | Update Sam's quantity to 1; pick 3 | chocolate chip now shows 1 batch | chocolate chip now shows 1 batch | Pass |
| 67 | Normal | View Inventory | Pick 4, then 1 | Table of all ingredients sorted A-Z with amount, unit, low-stock level | Table of all ingredients sorted A-Z with amount, unit, low-stock level | Pass |
| 68 | Normal | Add Ingredient | " Yeast ", 50, g, 10 | "yeast added."; shows in View as yeast 50 g, low 10 | "yeast added."; shows in View as yeast 50 g, low 10 | Pass |
| 69 | Invalid | Add Ingredient | Name: flour | "flour is already in inventory. Use Update instead." | "flour is already in inventory. Use Update instead." | Pass |
| 70 | Invalid | Add Ingredient | Amount: abc | "Please enter a number"; asks again | "Please enter a number"; asks again | Pass |
| 71 | Invalid | Add Ingredient | Amount: -5 | "Amount can't be negative."; asks again | "Amount can't be negative."; asks again | Pass |
| 72 | Boundary | Add Ingredient | Amount: 0 | Accepted | Accepted | Pass |
| 73 | Invalid | Add Ingredient | Unit: just Enter | "Unit can't be blank"; asks again | "Unit can't be blank"; asks again | Pass |
| 74 | Normal | Update Ingredient | flour, option 1, 3000 | "flour amount updated."; View shows 3000 | "flour amount updated."; View shows 3000 | Pass |
| 75 | Normal | Update Ingredient | flour, option 2, 500 | "flour now has 3500 g." | "flour now has 3500 g." | Pass |
| 76 | Normal | Update Ingredient | eggs, option 3, 12 | "eggs low-stock level updated."; View shows low 12 | "eggs low-stock level updated."; View shows low 12 | Pass |
| 77 | Invalid | Update Ingredient | Name: sugar | "Unknown ingredient. Choose from: ..."; asks again | "Unknown ingredient. Choose from: ..."; asks again | Pass |
| 78 | Invalid | Update Ingredient | flour, option 9 | "Please pick 1-4" | "Please pick 1-4" | Pass |
| 79 | Normal | Remove Ingredient | yeast (not in any recipe), y | "yeast removed."; gone from View | "yeast removed."; gone from View | Pass |
| 80 | Normal | Remove Ingredient | yeast, n | "Nothing was removed." | "Nothing was removed." | Pass |
| 81 | Invalid | Remove Ingredient | flour | "Can't remove flour. It is used in: ..." | "Can't remove flour. It is used in: ..." | Pass |
| 82 | Invalid | Inventory Menu | 9 | "Please pick 1-5"; menu shows again | "Please pick 1-5"; menu shows again | Pass |
| 83 | Normal | View Recipe | muffins | Table of what one batch of muffins uses | Table of what one batch of muffins uses | Pass |
| 84 | Invalid | View Recipe | xyz | "Unknown product. Choose from: ..."; asks again | "Unknown product. Choose from: ..."; asks again | Pass |
| 85 | Normal | Set Recipe Ingredient | muffins, milk, 250 | "milk changed in muffins."; View shows 250 ml | "milk changed in muffins."; View shows 250 ml | Pass |
| 86 | Normal | Set Recipe Ingredient | muffins, cocoa powder, 20 | "cocoa powder added to muffins." | "cocoa powder added to muffins." | Pass |
| 87 | Invalid | Set Recipe Ingredient | Ingredient: blueberries (not in inventory) | "Unknown ingredient. Choose from: ..."; asks again | "Unknown ingredient. Choose from: ..."; asks again | Pass |
| 88 | Boundary | Set Recipe Ingredient | Amount: 0 | "Amount must be more than 0..."; asks again | "Amount must be more than 0..."; asks again | Pass |
| 89 | Normal | Remove Recipe Ingredient | muffins, salt | "salt removed from muffins." | "salt removed from muffins." | Pass |
| 90 | Invalid | Remove Recipe Ingredient | muffins, yeast | "muffins doesn't use yeast." | "muffins doesn't use yeast." | Pass |
| 91 | Invalid | Recipes Menu | 9 | "Please pick 1-4"; menu shows again | "Please pick 1-4"; menu shows again | Pass |
| 92 | Empty data | Mark as Baked | No pending orders | "No pending orders." | "No pending orders." | Pass |
| 93 | Normal | Mark as Baked | jeff, muffins, 2 batches (enough stock) | "Order #1 marked as baked."; lists each ingredient used and what is left; flour 5000 -> 4500 | "Order #1 marked as baked."; lists each ingredient used and what is left; flour 5000 -> 4500 | Pass |
| 94 | Normal | Mark as Baked | Amy, chocolate chip, 5 batches (only 1000 g chips) | "Not enough stock... Nothing was subtracted." and "chocolate chips: short 500 g"; inventory unchanged | "Not enough stock... Nothing was subtracted." and "chocolate chips: short 500 g"; inventory unchanged | Pass |
| 95 | Boundary | Mark as Baked | Set chocolate chips to exactly 1500, bake Amy's order | Bakes; chocolate chips left: 0 | Bakes; chocolate chips left: 0 | Pass |
| 96 | Invalid | Mark as Baked | Order ID: abc | "Please enter a number." | "Please enter a number." | Pass |
| 97 | Invalid | Mark as Baked | Order ID: 9 | "No order with ID 9." | "No order with ID 9." | Pass |
| 98 | Normal | Mark as Baked | Order already baked | Not in the list; "No order with ID ..." if typed | Not in the list; "No order with ID ..." if typed | Pass |
| 99 | Persistence | Mark as Baked | Bake an order, close the app (Ctrl+C), restart | Order still "baked" and inventory still lowered (saved right after baking) | Order still "baked" and inventory still lowered (saved right after baking) | Pass |
| 100 | Normal | Picked up after baking | Orders > Update > baked order > 3 | "marked as picked up." | "marked as picked up." | Pass |
| 101 | Retest | Update Order | Same as #44, after removing the space | "Order #1 due date updated." | "Order #1 due date updated." | Pass |
| 102 | Retest | Cancel Order | Same as #55, after removing the space | "Order #2 canceled." | "Order #2 canceled." | Pass |
| 103 | Retest | Add Order | Same as #18 (product: CC), after switching to products from recipes | "Unknown product. Choose from: brownies, cake, chocolate chip, muffins, sugar"; asks again | "Unknown product. Choose from: brownies, cake, chocolate chip, muffins, sugar"; asks again | Pass |
| 104 | Missing file | Add Order | Delete RecipesData.JSON; add an order | "No recipes yet. Add recipes before taking orders." | "No recipes yet. Add recipes before taking orders." | Pass |
| 105 | Normal | Shortage Check | Two pending muffin orders; pick 6 | No crash; shortage results show | Crashed: TypeError (adding a number to a dictionary) | Fail |
| 106 | Retest | Shortage Check | Same as #105, after storing a plain number | No crash; "No shortages found." | No crash; "No shortages found." | Pass |
| 107 | Boundary | Shortage Check | Salt set to 0.4; only order is 1 batch of sugar (needs 0.5); pick 6 | "Shortage: 0.1 tsp of salt" | "No shortages found." (int() rounded 0.5 down to 0) | Fail |
| 108 | Retest | Shortage Check | Same as #107, after removing int() | "Shortage: 0.1 tsp of salt" | "Shortage: 0.1 tsp of salt", then a low-stock warning for salt | Pass |
| 109 | Boundary | Low Stock | Set eggs to 6 (low at 6); pick 6 | "LOW STOCK WARNING!!" with eggs: 6 each left | "LOW STOCK WARNING!!" with eggs: 6 each left (low at 6) | Pass |
| 110 | Boundary | Low Stock | Set eggs to 7 (low at 6); pick 6 | No warning for eggs | No warning for eggs | Pass |
| 111 | Normal | Low Stock | Eggs at 8; bake jeff's muffin order (uses 4) | Warning shows right after baking | "eggs: 4 each (left: 4)", then "LOW STOCK WARNING!!" with eggs: 4 each left (low at 6) | Pass |
| 112 | Missing file | Shortage Check | Delete InventoryData.JSON; restart; pick 6 | Each ingredient listed as "not in inventory"; no crash | Crashed: KeyError 'flour' | Fail |
| 113 | Retest | Shortage Check | Same as #112, after checking `not in inventory` first | Each ingredient listed as "not in inventory"; no crash | "Shortage: flour is not in inventory." and the rest listed; no crash | Pass |
| 114 | Bad file | Shortage Check | Break RecipesData.JSON; restart with a pending order; pick 6 | "No recipe for muffins, so it was skipped."; no crash | Crashed: KeyError 'muffins' | Fail |
| 115 | Retest | Shortage Check | Same as #114, after checking `not in recipes` first | "No recipe for muffins, so it was skipped."; no crash | "No recipe for muffins, so it was skipped."; no crash | Pass |
| 116 | Empty data | Shortage Check | No pending orders; pick 6 | "No shortages found." | "No shortages found." | Pass |
| 117 | Normal | Save and Restart | Add an order, pick 7, run the app again, view orders | The new order is still there | The new order is still there with the same status | Pass |
| 118 | Normal | Save Data | Add order, pick 7, restart | Order still there | Order still there | Pass |
| 119 | Persistence | Save Data | Restock flour +500, back to menu, Ctrl+C, restart | Flour still +500 | Flour 5500 g | Pass |
| 120 | Persistence | Save Data | Add order, back to menu, Ctrl+C, restart | Order still there | Order lost | Fail |
| 121 | Persistence | Save Data | Change recipe amount, back to menu, Ctrl+C, restart | Change still there | Old amount back | Fail |
| 122 | Empty data | Load Data | Delete all 3 files, start app | 3 load errors; menu shows | 3 load errors; menu shows | Pass |
| 123 | Invalid | Load Data | `{bad` in RecipesData.JSON, start, pick 7 | Error; no recipes; no crash; file becomes `{}` | Same | Pass |
| 124 | Invalid | Load Data | `{}` in OrdersData.JSON, add order | Order added, no crash | Crash: AttributeError (dict has no append) | Fail |
| 125 | Empty data | Shortage Check | No orders, no inventory; pick 6 | "No shortages found." | "No shortages found." | Pass |
| 126 | Normal | Shortage Check | Choc chip x2 (600 g); chips 1000 | "No shortages found." | "No shortages found." | Pass |
| 127 | Normal | Shortage Check | Choc chip x5 (1500 g); chips 1000 | Short 500 g chips | Short 500 g chips | Pass |
| 128 | Normal | Shortage Check | Two choc chip x2 orders (1200 g); chips 1000 | Short 200 g chips | Short 200 g chips | Pass |
| 129 | Normal | Shortage Check | Flour 800; muffins x2 + cake x2 (1000 g) | Short 200 g flour | Short 200 g flour | Pass |
| 130 | Boundary | Shortage Check | Chips 900; choc chip x3 (900 g) | "No shortages found." | "No shortages found." | Pass |
| 131 | Boundary | Shortage Check | Chips 899; choc chip x3 (900 g) | Short 1 g chips | Short 1 g chips | Pass |
| 132 | Normal | Shortage Check | Only baked/picked up orders; chips 10 | "No shortages found." | "No shortages found." | Pass |
| 133 | Normal | Shortage Check | Choc chip x2, update to x4 (1200 g) | Short 200 g chips | Short 200 g chips | Pass |
| 134 | Normal | Shortage Check | Baking powder 5; cake x3 (7.5 tsp) | Short 2.5 tsp | Short 2.5 tsp | Pass |
| 135 | Normal | Shortage Check | Choc chip x5; pick 6, then View Inventory | Inventory unchanged | Inventory unchanged | Pass |
| 136 | Invalid | Shortage Check | Remove muffins recipe, keep muffins order | "No recipe for muffins" skipped; no crash | Same | Pass |
| 137 | Invalid | Shortage Check | Remove cocoa powder from inventory; brownies x1 | "cocoa powder is not in inventory" | Same | Pass |
| 138 | Normal | Shortage Check | Flour 900; choc chip x5 | Shortage lines first, then low stock warning | Same | Pass |
| 139 | Normal | Low Stock | All above low level; pick 6 | No warning | No warning | Pass |
| 140 | Normal | Low Stock | Flour 900 (low 1000); pick 6 | Warning: flour 900 g | Warning: flour 900 g | Pass |
| 141 | Boundary | Low Stock | Flour 1000 (low 1000); pick 6 | Warning shows | Warning shows | Pass |
| 142 | Boundary | Low Stock | Flour 1001 (low 1000); pick 6 | No warning | No warning | Pass |
| 143 | Normal | Low Stock | Brown sugar 300, butter 500, flour 1000; pick 6 | One warning, A-Z list | Same | Pass |
| 144 | Normal | Low Stock | Flour 900, restock +500; pick 6 | Flour not in warning | No warning | Pass |
| 145 | Normal | Low Stock | Bake choc chip x3 | Warning: chips 100 g | Warning: chips 100 g | Pass |
| 146 | Invalid | Low Stock | Remove "low" from flour, start, pick 6 | No crash | Crash: KeyError 'low' | Fail |
