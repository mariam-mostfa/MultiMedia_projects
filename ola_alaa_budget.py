def check_budget():
    budget = int(input("Enter your budget: "))
    cost = int(input("Enter item cost: "))
    if cost <= budget:
        remaning = budget - cost
        print(f"You can afford this item! You’ll have {remaning} left.")
    else:
        needed = cost - budget 
        print(f"Sorry, you need {needed} more to afford this item.")

check_budget()


      
