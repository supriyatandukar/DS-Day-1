# Positive or Negative
num = int(input("Enter a number: "))
if num < 0:
    print (f"The number you entered is negative.")
elif num == 0: 
    print (f"The number you entered is zero.")
else:
    print (f"The number you entered is positive.")


# Even or Odd
evenOrOdd = int(input("Enter a number: "))
if evenOrOdd % 2 == 0:
    print ("Even.")
else:
    print ("Odd.")


# Online Store Discount
user = input("Enter your name: ")
cart = int(input("Enter the total price: "))
membership = input("Enter membership (regular/ silver/ gold): ").lower()
if membership == "silver":
    discount = 5/100 * cart
elif membership == "gold":
    discount = 10/100 * cart
elif membership == "regular":
    discount = 0
else:
    print("Invalid membership type")

if cart > 10000:
    discount += 5/100 * cart

finalPrice = cart - discount

print(f"Name: {user}")
print(f"Membership: {membership}")
print(f"Discount: {discount}")
print(f" Total Price: {finalPrice}")


# Airport Security Check
age = int(input("Enter your age: "))
has_passport = input("Do you have passport? (y/n)").lower()
has_ticket = input("Do you have ticket? (y/n)").lower()
bag_weight = float(input("Enter your bag weight: "))
is_international = input("Are you international? (y/n)").lower()

if has_passport == "n":
    print("Cannot board: Passport Missing!")
if has_ticket == "n":
    print("Cannot board: Ticket Missing!")

if is_international == "n":
    if bag_weight <= 7:
        print ("Cabin bag approved.")
    elif bag_weight > 15:
        print ("Extra baggage fee required.")
    else:
        print("Bag too heavy!")

elif is_international == "y":
    if bag_weight > 20:
        print("Bag rejected.")
    else:
        print("International baggage accepted.")

print(f"Age: {age}")
print(f"Passport: {has_passport}")
print(f"Ticket: {has_ticket}")
print(f"Bag weight: {bag_weight}")
print(f"International: {is_international}")


# Mini Game Character Creator
name = input("Enter your name: ")
age = int(input("Enter your age: "))
character_type = input("Select your character type (warrior, mage, archer): ").lower()
weapon = input("Select your weapon (sword, staff, bow): ").lower()
has_magic = input("Does your character have magic? (y/n)").lower()

if character_type == "warrior":
    print("Good one, warrior!")
    if weapon == "sword":
        print("Strong warrior!")
    else:
        print("Good choice. But a warrior should probably use a sword!")

elif character_type == "mage":
    if weapon == "staff":
        if has_magic == 'y':
            print("Powerful mage!")
        elif has_magic == "n":
            print("You have the staff, but no magic!")
        else:
            print("Please enter y or n.")
    else:
        print("Mages need a staff.")

elif character_type == "archer":
    if weapon == "bow":
        print("Deadly archer!")
    else:
        print("Could be better, an archer needs a bow!")

if age < 18:
    print("You are still a young adventurer. Be cautious and good luck!")
else:
    print("You are probably an experienced ones, even if you're not, that's fine. Good luck!")

    






