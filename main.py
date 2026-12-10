import json
#Small Business Order and Ingredient Tracker
#Team 18: Alec Frazier, Isaac Kirby, Joseph Jensen
#Terminal app for tracking bakery orders, ingredients, and what to bake.

# ---------- Orders and bake list (Alec) ----------

def get_customer():
    while True:
        name = input("Customer name: ").strip()
        #Keeps asking until the name isn't blank
        if name != "":
            return name
        print("Name can't be blank")

def get_quantity():
    while True:
        text = input("Quantity (batches): ").strip()
        # Keeps asking until the quantity is a whole number above 0
        try:
            quantity = int(text)
            if quantity > 0:
                return quantity
            print("Quantity must be more than 0.")
        except ValueError:
            print("Please enter a whole number")

def get_due_date():
    while True:
        date = input("Due date (YYYY-MM-DD): ").strip()
        parts = date.split("-")
        # Checks the date is YYYY-MM-DD with a real month (1-12) and day (1-31)
        if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit():
            if len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2:
                month = int(parts[1])
                day = int(parts[2])
                if 1 <= month <= 12 and 1 <= day <= 31:
                    return date

        print("Use YYYY-MM-DD")

def next_order_id(orders):
    #Find highest ID so far and add 1
    highest = 0
    for order in orders:
        if order["id"] > highest:
            highest = order["id"]
    return highest + 1

def add_order(orders, recipes):
    print()
    print("------ Add Order ------")
    if len(recipes) == 0:
        print("No recipes yet. Add recipes before taking orders.")
        return
    customer = get_customer()
    product = pick_product(recipes)
    quantity = get_quantity()
    due = get_due_date()
    order = {"id": next_order_id(orders), "customer": customer, "product": product, "quantity": quantity, "due": due, "status": "pending"}
    orders.append(order)
    print(f"Order #{order['id']} added for {customer}.")

def order_due(order):
    #Used by sorted() to sort orders by due date
    return order["due"]

def print_order_table(order_list):
    print(f"{'ID':<4}{'Customer':<15}{'Product':<16}{'QTY':<5}{'Due':<12}{'Status':<10}")
    print("-" *62)
    for order in sorted(order_list, key=order_due):
        print(f"{order['id']:<4}{order['customer']:<15}{order['product']:<16}{order['quantity']:<5}{order['due']:<12}{order['status']:<10}")

def view_order(orders):
    print()
    print("------ All Orders ------")
    if len(orders) == 0:
        print("No orders yet.")
        return
    print_order_table(orders)


def search_order(orders):
    print()
    print("------ Search Orders ------")
    if len(orders) == 0:
        print("No orders yet.")
        return
    name = input("Customer name to search: ").strip().lower()
    while name == "":
        print("Name can't be blank")
        name = input("Customer name to search: ").strip().lower()
    matches = []
    for order in orders:
        if name in order["customer"].lower():
            matches.append(order)
    if len(matches) == 0:
        print(f"No orders found for '{name}'.")
    else:
        print_order_table(matches)

def pick_order(orders):
    #asks for an order id and return that order, or none if not found
    text = input("Order ID: ").strip()
    try:
        order_id = int(text)
    except ValueError:
        print("Please enter a number.")
        return None
    for order in orders:
        if order["id"] == order_id:
            return order
    print(f"No order with ID {order_id}.")
    return None

def update_order(orders):
    print()
    print("------ Update Order ------")
    if len(orders) == 0:
        print("No orders yet.")
        return
    print_order_table(orders)
    order = pick_order(orders)
    if order is None:
        return
    print()
    print("1. Change quantity")
    print("2. Change due date")
    print("3. Mark as picked up")
    print("4. Back")
    choice = input("Pick a number 1-4: ").strip()

    if choice == "1" or choice == "2":
        if order["status"] != "pending":
            print("Only pending orders can be changed.")
        elif choice == "1":
            order["quantity"] = get_quantity()
            print(f"Order #{order['id']} quantity updated.")
        else: 
            order["due"] = get_due_date()
            print(f"Order #{order['id']} due date updated.")
    elif choice == "3":
        if order["status"] == "baked":
            order["status"] = "picked up"
            print(f"Order #{order['id']} marked as picked up.")
        else:
            print("Only baked orders can be picked up.")
    elif choice == "4":
        return
    else:
        print("Please pick 1-4")

def cancel_order(orders):
    print()
    print("------ Cancel Order ------")
    if len(orders) == 0:
        print("No orders yet.")
        return
    print_order_table(orders)
    order = pick_order(orders)
    if order is None:
        return
    if order["status"] != "pending":
        print("Only pending orders can be canceled.")
        return
    confirm = input(f"Cancel order #{order['id']} for {order['customer']}? (y/n): ").strip().lower()
    if confirm == "y":
        orders.remove(order)
        print(f"Order #{order['id']} canceled.")
    else:
        print("Nothing was canceled.")

def manage_orders(orders, recipes):
    #Alec: add, view, search, update, cancel orders
    while True:
        print()
        print("------ Orders ------")
        print("1. Add order")
        print("2. View orders")
        print("3. Search by customer")
        print("4. Update order")
        print("5. Cancel order")
        print("6. Back to main menu")
        choice = input("Pick a number 1-6: ").strip()
        
        if choice == "1":
            add_order(orders, recipes)
        elif choice == "2":
            view_order(orders)
        elif choice == "3":
            search_order(orders)
        elif choice == "4":
            update_order(orders)
        elif choice == "5":
            cancel_order(orders)
        elif choice == "6":
            return
        else:
            print("Please pick 1-6")


def row_earliest(row):
    #Used by sorted() to sort bake list rows by earliest due date
    return row["earliest"]

def show_bake_list(orders):
    #Alec: total pending orders by product, sorted by due date
    print()
    print("------ Bake List ------")
    #Add up batches for each product across all pending orders
    totals = {}
    for order in orders:
        if order["status"] == "pending":
            product = order["product"]
            if product in totals:
                totals[product]["batches"] += order["quantity"]
                if order["due"] < totals[product]["earliest"]:
                    totals[product]["earliest"] = order["due"]
            else:
                totals[product] = {"product": product, "batches": order["quantity"], "earliest": order["due"]}

    if len(totals) == 0:
        print("No pending orders.")
        return

    print(f"{'Product':<16}{'Batches':<9}{'Earliest Due':<12}")
    print("-" *37)
    for row in sorted(totals.values(), key=row_earliest):
        print(f"{row['product']:<16}{row['batches']:<9}{row['earliest']:<12}")

#---------- Inventory, recipes, and baking (Isaac) ----------
    
def get_ingredient_name():
    #Asks for an ingredient name and cleans it so "Flour " and "flour" match
    while True:
        name = input("Ingredient name: ").strip().lower()
        if name != "":
            return name
        print("Name can't be blank")

def get_amount(prompt):
    #Keeps asking until the user types a number that is 0 or more
    while True:
        text = input(prompt).strip()
        try:
            amount = float(text)
            if amount >= 0:
                return amount
            print("Amount can't be negative.")
        except ValueError:
            print("Please enter a number")

def pick_ingredient(inventory):
    #Asks for an ingredient that is already in inventory and returns its name
    while True:
        name = get_ingredient_name()
        if name in inventory:
            return name
        print("Unknown ingredient. Choose from:", ", ".join(sorted(inventory)))

def view_inventory(inventory):
    print()
    print("------ Inventory ------")
    if len(inventory) == 0:
        print("No ingredients yet.")
        return
    print(f"{'Ingredient':<18}{'Amount':>10}  {'Unit':<6}{'Low at':>8}")
    print("-" * 44)
    for name in sorted(inventory):
        item = inventory[name]
        print(f"{name:<18}{item['quantity']:>10g}  {item['unit']:<6}{item.get('low', 0):>8g}")

def add_ingredient(inventory):
    print()
    print("------ Add Ingredient ------")
    name = get_ingredient_name()
    if name in inventory:
        print(f"{name} is already in inventory. Use Update instead.")
        return
    quantity = get_amount("Amount on hand: ")
    unit = input("Unit (g, ml, tsp, each): ").strip().lower()
    while unit == "":
        print("Unit can't be blank")
        unit = input("Unit (g, ml, tsp, each): ").strip().lower()
    low = get_amount("Warn me when it drops to: ")
    inventory[name] = {"quantity": quantity, "unit": unit, "low": low}
    print(f"{name} added.")

def update_ingredient(inventory):
    print()
    print("------ Update Ingredient ------")
    if len(inventory) == 0:
        print("No ingredients yet.")
        return
    view_inventory(inventory)
    name = pick_ingredient(inventory)
    print()
    print("1. Set amount on hand")
    print("2. Add to amount (restock)")
    print("3. Change low-stock level")
    print("4. Back")
    choice = input("Pick a number 1-4: ").strip()

    if choice == "1":
        inventory[name]["quantity"] = get_amount("New amount: ")
        print(f"{name} amount updated.")
    elif choice == "2":
        added = get_amount("Amount to add: ")
        inventory[name]["quantity"] += added
        print(f"{name} now has {inventory[name]['quantity']:g} {inventory[name]['unit']}.")
    elif choice == "3":
        inventory[name]["low"] = get_amount("New low-stock level: ")
        print(f"{name} low-stock level updated.")
    elif choice == "4":
        return
    else:
        print("Please pick 1-4")

def remove_ingredient(inventory, recipes):
    print()
    print("------ Remove Ingredient ------")
    if len(inventory) == 0:
        print("No ingredients yet.")
        return
    view_inventory(inventory)
    name = pick_ingredient(inventory)
    #Don't let the user remove something a recipe still needs
    used_by = []
    for product in recipes:
        if name in recipes[product]:
            used_by.append(product)
    if len(used_by) > 0:
        print(f"Can't remove {name}. It is used in:", ", ".join(used_by))
        return
    confirm = input(f"Remove {name}? (y/n): ").strip().lower()
    if confirm == "y":
        del inventory[name]
        print(f"{name} removed.")
    else:
        print("Nothing was removed.")

def manage_inventory(inventory, recipes):
    #Isaac: view, add, update, and remove ingredients
    while True:
        print()
        print("------ Inventory ------")
        print("1. View inventory")
        print("2. Add ingredient")
        print("3. Update ingredient")
        print("4. Remove ingredient")
        print("5. Back to main menu")
        choice = input("Pick a number 1-5: ").strip()

        if choice == "1":
            view_inventory(inventory)
        elif choice == "2":
            add_ingredient(inventory)
        elif choice == "3":
            update_ingredient(inventory)
        elif choice == "4":
            remove_ingredient(inventory, recipes)
        elif choice == "5":
            return
        else:
            print("Please pick 1-5")

def pick_product(recipes):
    #Asks for a product that has a recipe and returns its name
    while True:
        product = input("Product: ").strip().lower()
        if product in recipes:
            return product
        print("Unknown product. Choose from:", ", ".join(sorted(recipes)))

def view_recipe(recipes):
    print()
    print("------ View Recipe ------")
    if len(recipes) == 0:
        print("No recipes yet.")
        return
    product = pick_product(recipes)
    print_recipe(recipes, product)

def print_recipe(recipes, product):
    print()
    print(f"One batch of {product} uses:")
    if len(recipes[product]) == 0:
        print("  (no ingredients yet)")
        return
    print(f"{'Ingredient':<18}{'Amount':>8}  {'Unit':<6}")
    print("-" * 34)
    for ingredient in sorted(recipes[product]):
        item = recipes[product][ingredient]
        print(f"{ingredient:<18}{item['quantity']:>8g}  {item['unit']:<6}")

def set_recipe_ingredient(recipes, inventory):
    print()
    print("------ Set Recipe Ingredient ------")
    if len(recipes) == 0:
        print("No recipes yet.")
        return
    if len(inventory) == 0:
        print("Add ingredients to inventory first.")
        return
    product = pick_product(recipes)
    print_recipe(recipes, product)
    #The ingredient must be in inventory so baking can subtract it later
    ingredient = pick_ingredient(inventory)
    unit = inventory[ingredient]["unit"]
    while True:
        amount = get_amount(f"Amount per batch ({unit}): ")
        if amount > 0:
            break
        print("Amount must be more than 0. Use Remove to take it out of the recipe.")
    if ingredient in recipes[product]:
        print(f"{ingredient} changed in {product}.")
    else:
        print(f"{ingredient} added to {product}.")
    recipes[product][ingredient] = {"quantity": amount, "unit": unit}

def remove_recipe_ingredient(recipes):
    print()
    print("------ Remove Recipe Ingredient ------")
    if len(recipes) == 0:
        print("No recipes yet.")
        return
    product = pick_product(recipes)
    if len(recipes[product]) == 0:
        print(f"{product} has no ingredients to remove.")
        return
    print_recipe(recipes, product)
    ingredient = input("Ingredient to remove: ").strip().lower()
    if ingredient in recipes[product]:
        del recipes[product][ingredient]
        print(f"{ingredient} removed from {product}.")
    else:
        print(f"{product} doesn't use {ingredient}.")

def manage_recipes(recipes, inventory):
    #Isaac: set what ingredients each product uses per batch
    while True:
        print()
        print("------ Recipes ------")
        print("1. View a recipe")
        print("2. Add or change an ingredient")
        print("3. Remove an ingredient")
        print("4. Back to main menu")
        choice = input("Pick a number 1-4: ").strip()

        if choice == "1":
            view_recipe(recipes)
        elif choice == "2":
            set_recipe_ingredient(recipes, inventory)
        elif choice == "3":
            remove_recipe_ingredient(recipes)
        elif choice == "4":
            return
        else:
            print("Please pick 1-4")

def mark_order_baked(orders, inventory, recipes):
    #Isaac: mark an order baked and subtract its ingredients
    print()
    print("------ Mark Order as Baked ------")
    pending = []
    for order in orders:
        if order["status"] == "pending":
            pending.append(order)
    if len(pending) == 0:
        print("No pending orders.")
        return False
    print_order_table(pending)
    order = pick_order(pending)
    if order is None:
        return False
    product = order["product"]
    if product not in recipes:
        print(f"No recipe for {product}. Add one under Recipes first.")
        return False

    #First pass: work out what this order needs and check every ingredient
    needed = {}
    short = []
    for ingredient in recipes[product]:
        amount = recipes[product][ingredient]["quantity"] * order["quantity"]
        needed[ingredient] = amount
        if ingredient not in inventory:
            short.append(f"{ingredient}: not in inventory")
        elif inventory[ingredient]["quantity"] < amount:
            missing = amount - inventory[ingredient]["quantity"]
            short.append(f"{ingredient}: short {missing:g} {inventory[ingredient]['unit']}")

    if len(short) > 0:
        print(f"Not enough stock to bake order #{order['id']}. Nothing was subtracted.")
        for line in short:
            print("  " + line)
        return False

    #Second pass: everything is there, so subtract it all
    for ingredient in needed:
        inventory[ingredient]["quantity"] -= needed[ingredient]
    order["status"] = "baked"
    print(f"Order #{order['id']} marked as baked. Ingredients used:")
    for ingredient in sorted(needed):
        print(f"  {ingredient}: {needed[ingredient]:g} {inventory[ingredient]['unit']} (left: {inventory[ingredient]['quantity']:g})")
    return True

#---------- Shortages, low stock, and saving (Joseph) ----------

def check_shortages(inventory, orders, recipes):
    #Joseph: compare pending orders to inventory and list what is short
    print()
    print("------ Shortage Check ------")    
    products_needed = {}
    for order in orders:
        if order["status"] == "pending":
            if order["product"] in products_needed:
                products_needed[order["product"]] += order["quantity"]
            else:
                products_needed[order["product"]] = order["quantity"]
    
    all_ingredients = {}
    for product in products_needed:
        quantity = products_needed[product]
        if product not in recipes:
            print(f"No recipe for {product}, so it was skipped.")
        else:
            for ingredient in recipes[product]:
                total_needed = recipes[product][ingredient]["quantity"] * quantity
                if ingredient not in all_ingredients:
                    all_ingredients[ingredient] = total_needed
                else:
                    all_ingredients[ingredient] += total_needed

    count = 0
    for ingredient, total_needed in all_ingredients.items():
        if ingredient not in inventory:
            print(f"Shortage: {ingredient} is not in inventory.")
            count += 1
        elif inventory[ingredient]["quantity"] < total_needed:
            missing = total_needed - inventory[ingredient]["quantity"]
            print(f"Shortage: {missing:g} {inventory[ingredient]['unit']} of {ingredient}")
            count += 1

    if count == 0:
        print("No shortages found.")            
    show_low_stock(inventory)

def show_low_stock(inventory):
    #Warns about any ingredient at or below its low-stock level.
    low_items = []
    for name in sorted(inventory):
        if inventory[name]["quantity"] <= inventory[name]["low"]:
            low_items.append(name)
    if len(low_items) > 0:
        print()
        print("LOW STOCK WARNING!!")
        for name in low_items:
            item = inventory[name]
            print(f"  {name}: {item['quantity']:g} {item['unit']} left (low at {item['low']:g})")

def save_data(orders, inventory, recipes):
    #Joseph: save orders, inventory, and recipes to files
    try:
        with open("OrdersData.JSON", "w") as file:
            json.dump(orders, file)
        with open("InventoryData.JSON", "w") as file:
            json.dump(inventory, file)
        with open("RecipesData.JSON", "w") as file:
            json.dump(recipes, file)
    except Exception as e:
        print(f"Error saving data: {e}")

def load_data(filename, default):
    #Joseph: returns data from selected file
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except Exception as e:
        print(f"Error loading data: {e}")
        return default


# ---------- Main menu ----------

def show_menu():
    print()
    print("------ Order and Ingredient Tracker ------")
    print("1. Orders")
    print("2. Mark order as baked")
    print("3. Bake list")
    print("4. Inventory")
    print("5. Recipes")
    print("6. Shortage check")
    print("7. Save and exit")


def get_menu_choice():
    #Keeps asking until the user types a number from 1-7
    while True:
        choice = input("Pick an option (1-7): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= 7:
            return int(choice)
        print("Please pick 1-7")
        show_menu()


def main():
    orders = load_data("OrdersData.JSON", [])
    inventory = load_data("InventoryData.JSON", {})
    recipes = load_data("RecipesData.JSON", {})
    running = True
    while running:
        show_menu()
        choice = get_menu_choice()

        if choice == 1:
            manage_orders(orders, recipes)
        elif choice == 2:
            if mark_order_baked(orders, inventory, recipes):
                save_data(orders, inventory, recipes)
                show_low_stock(inventory)
        elif choice == 3:
            show_bake_list(orders)
        elif choice == 4:
            manage_inventory(inventory, recipes)
            save_data(orders, inventory, recipes)
        elif choice == 5:
            manage_recipes(recipes, inventory)
        elif choice == 6:
            check_shortages(inventory, orders, recipes)
        elif choice == 7:
            save_data(orders, inventory, recipes)
            print("Goodbye!")
            running = False
        if running:
            input("\nPress Enter to go back to the menu...")


main()
