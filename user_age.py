
while True:
    age = input("Enter your age (or type 'exit' to quit): ")
    
    if age == "exit":
        print("Goodbye!")
        break
    
    # convert input to integer
    try:
        age_num = int(age)   
        if age_num >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
    except ValueError:
        print("Invalid input. Please enter a number.")
12
