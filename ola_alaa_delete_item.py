def remove_from_list():
    
    items = ["apple", "banana", "orange", "grape", "mango"]

    
    print("Current list:", items)

    
    item_to_remove = input("Enter the item you want to remove: ").lower()

   
    if item_to_remove in items:
        items.remove(item_to_remove)
        print(f"{item_to_remove} has been removed successfully!")
        print("Updated list:", items)
    else:
        print(f"Sorry, '{item_to_remove}' was not found in the list.")
remove_from_list()