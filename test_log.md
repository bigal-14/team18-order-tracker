# Test Log: Small Business Order and Ingredient Tracker

Team 18: Alec Frazier, Isaac Kirby, Joseph Jensen

## Main Menu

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
| 21 | Boundary | Add Order | Quantity: 0 | "Quantity must be more than 0."; asks again | "Quantity must be more than 0."; asks again | Pass || 22 | Boundary | Add Order | Quantity: `1` | Accepted; asks for due date | Accepted; asks for due date | Pass |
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