print("Pet Age Calculator")
print("Please Select your pet type:")
print("1. Dog")
print("2. Cat")
print("3. Bird")
print("4. Hamster")
pet_type = int(input("Enter the number corresponding to your pet type: "))
pet_age = int(input("Enter your pet's age in human years: "))
if pet_type == 1:  # Dog
    if pet_age <= 2:
        dog_years = pet_age * 24
    elif pet_age > 2:
        dog_years = 24 + (pet_age - 2) * 4
    else:
        dog_years = 24 * (pet_age) * 4
    print(f"Your dog's age in dog years is: {dog_years} years! Woof!")
    if pet_type == 2:  # Cat
        if pet_age <= 2:
            cat_years = pet_age * 24
        elif pet_age > 2:
            cat_years = 24 + (pet_age - 2) * 4
        else:
            cat_years = 24 * (pet_age) * 4
        print(f"Your cat's age in cat years is: {cat_years} years! Meow!")
if pet_type == 3:  # Bird
    if pet_age <= 1:
        bird_years = pet_age * 9
    elif pet_age >= 1:
        bird_years = 9 * (pet_age)
    else:
        bird_years = 9 * (pet_age)
    print(f"Your bird's age in bird years is: {bird_years} years! Chirp!")
if pet_type == 4:  # Hamster
    if pet_age <= 1:
        hamster_years = pet_age * 25
    elif pet_age >= 1:
        hamster_years = 25 * (pet_age)
    else:
        hamster_years = 25 * (pet_age)
    print(
        f"Your hamster's age in hamster years is: {hamster_years} years! Squeak!")
