# Exercise 1:

def check_letter():

    letter = input("Enter a letter: ")

    letter = letter.lower()

    if not letter. isalpha() or len(letter) != 1:
        print("Invalid input. Please enter a single letter.")
        
        elif letter in "aeiou":
            print("The letter is a vowel.")
        else:
            print("The letter is a consonant.")

            check_letter()






# Exercise 2:

def check_voting_eligibility():

    age_input = input("Enter your age: ")

    if not age_input.isdigit():
        print("Invalid input. Please enter a valid age.")
        return

        age = int(age_input)

    if age < 0:
        print("Invalid input. Age cannot be negative.")

        if age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")

            check_voting_eligibility()


# Exercise 3:

def calculate_dog_years():

    age_input = input("input a dog's age ")
     
     if age <= 2:
        dog_years = age * 10

        else: dog_years = 20 + (age - 2) * 7

        print(f"The dog's age in dog years is: {dog_years}")

        calculate_dog_years()




# Exercise 4:

def weather_advice():

   cold = input("Is it cold outside? (yes/no): ")
   raining = input("Is it raining outside? (yes/no): ")

   if cold == "yes" and raining == "yes":
       print("It's cold and rainy. Wear a coat and take an umbrella.")

       elif cold == "yes" and raining == "no":
           print("It's cold but not rainy. Wear a coat.")

    elif cold == "no" and raining == "yes":
        print("It's not cold but rainy. Take an umbrella.")

        else:
            print("It's not cold and not rainy. Enjoy the weather!")

weather_advice()


# Exercise 5:

def determine_season():

    month = input ("Enter the month (1-12): ")
    day = input ("Enter the day (1-31): ")

    if (month == "Dec" and day >= 21) or (month in ["Jan", "Feb"]) or (month == "Mar" and day <= 19):
        season = "Winter"

    
    elif (month == "Mar" and day >= 20) or (month in ["Apr", "May"]) or (month == "Jun" and day <= 20):
        season = "Spring"

    
    elif (month == "Jun" and day >= 21) or (month in ["Jul", "Aug"]) or (month == "Sep" and day <= 21):
        season = "Summer"

    
    else:
        season = "Fall"

    print(f"{month} {day} is in {season}.")


determine_season()