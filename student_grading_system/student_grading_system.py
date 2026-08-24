
 
name = input("Enter the student's full name: ")
name_upper = name.upper()
print("Your name in uppercase is:", name_upper)

def update_degrees(name_upper):
    subjects = ["math", "english", "science"]
    degrees = {
        "math": 90,
        "english": 85,
        "science": 95,
    }

    while True:
        chosen_subject = input(f"Write the subject that changes the degree: {subjects} ")
        if chosen_subject in subjects:
            print("You have chosen:", chosen_subject)
            break
        else:
            print("Invalid subject. Please try again.")
#-----------------------------------------------------------------------

    while True:
        try:
            change_degree = float(input("Enter the new degree (0-100): "))
            if 0 <= change_degree <= 100:
                degrees[chosen_subject] = change_degree
                print(f"The new degree for {chosen_subject} is now {degrees[chosen_subject]}")
                break
            else:
                print("Please enter a score from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a valid number for the degree.")
            
#---------------------------------------------------------------------------
    for subj in subjects:
        print(f"Student's name: {name_upper} and degree in {subj}: {degrees[subj]}")

    while True:
        new_sub = input("Do you want to add a new subject? yes or no: ").lower()
        if new_sub == "yes":
            new_subject = input("Add subject: ")
            subjects.append(new_subject)

            while True:
                try:
                    new_degree = float(input("Enter the new degree (0-100): "))
                    if 0 <= new_degree <= 100:
                        degrees[new_subject] = new_degree
                        print(f"The new degree for {new_subject} is now {degrees[new_subject]}")
                        print(degrees)
                        break
                    else:
                        print("Please enter a score from 0 to 100.")
                except ValueError:
                    print("Invalid input. Please enter a valid number for the degree.")
        elif new_sub == "no":
            print("Thank you for using the program.")
            break
        else:
            print("Please answer 'yes' or 'no'.")

    print("Thank you for using the program.")
    
    

update_degrees(name_upper)