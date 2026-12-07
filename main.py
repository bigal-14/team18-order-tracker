#Small Business Order and Ingredient Tracker
#Team 18: Alec Frazier, Isaac Kirby, Joseph Jensen
# Main menu. Each option calls a function
#Placeholder functions just print "coming soon" until the owner fills them in

# ---------- Placeholder functions (each owner replaces theirs) ----------

def manage_orders():
    #Alec: add, view, search, update, cancel orders
    print("Orders: coming soon!")

def mark_order_baked():
    #Isaac: mark an order baked and subtract its ingredients
    print("Mark as baked: coming soon!")

def show_bake_list():
    #Alec: total pending orders by product, sorted by due date
    print("Bake list: coming soon!")

def manage_inventory():
    #Isaac: add, update, remove ingredients
    print("Inventory: coming soon!")

def manage_recipes():
    #Isaac: set what ingredients each product uses per batch
    print("Recipes: coming soon!")

def check_shortages():
    #Joseph: compare pending orders to inventory and list what is short
    print("Shortage check: coming soon!")

def save_data():
    #Joseph: save orders, inventory, and recipes to files
    print("Saving: coming soon!")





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
    running = True
    while running:
        show_menu()
        choice = get_menu_choice()

        if choice == 1:
            manage_orders()
        elif choice == 2:
            mark_order_baked()
        elif choice == 3:
            show_bake_list()
        elif choice == 4:
            manage_inventory()
        elif choice == 5:
            manage_recipes()
        elif choice == 6:
            check_shortages()
        elif choice == 7:
            save_data()
            print("Goodbye!")
            running = False
        if running:
            input("\nPress Enter to go back to the menu...")
main()