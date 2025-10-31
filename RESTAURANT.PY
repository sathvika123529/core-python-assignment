def add_item(menu, item):
    menu.append(item)
    return menu

def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} not found in the menu.")
    return menu

def check_availability(menu, item):
    if item in menu:
        return f"{item} is available"
    else:
        return f"{item} is not available"


initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
add_item_name = "Tacos"
remove_item_name = "Salad"
check_item_name = "Pizza"

menu = add_item(initial_menu, add_item_name)
menu = remove_item(menu, remove_item_name)
print("Updated menu:", menu)
print("Availability:", check_availability(menu, check_item_name))


