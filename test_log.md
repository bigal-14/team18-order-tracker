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
