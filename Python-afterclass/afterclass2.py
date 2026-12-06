age = int(input("How old are you?:"))

adult = input("is there an adult with you ?: ")

can_swim = input("Can you swim 25 meters ?: ")


if age >= 13 and can_swim.lower() == "yes":
    print("You can go in the deep end.")
elif adult.lower() == "yes" and can_swim.lower() == "yes":
    print("You can go in the deep end.")
else:
    print("You can only go in the shallow end.")