
# Rooms
r1 = "Single"
r2 = "Double"
r3 = "Deluxe"

# Price
p1 = 1000
p2 = 2000
p3 = 3000

# Status(False = Available)
s1 = False
s2 = False
s3 = False

while True:
    print("\n1. Show Rooms")
    print("2. Book Room")
    print("3. Cancel Room")
    print("4. Bill")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Show Rooms
    if  choice == "1":
        print(r1, "-", p1, "-", "Free" if not s1 else "Booked")
        print(r2, "-", p2, "-", "Free" if not s2 else "Booked")
        print(r3, "-", p3, "-", "Free" if not s3 else "Booked")

    # Book Room
    elif  choice == "2":
        n = input("Enter room name: ").lower()

        if n == "single":
            if not s1:
                s1 = True
                print("Booked")
            else:
                print("Already booked")

        elif n == "double":
            if not s2:
                s2 = True
                print("Booked")
            else:
                print("Already booked")

        elif n == "deluxe":
            if not s3:
                s3 = True
                print("Booked")
            else:
                print("Already booked")

        else:
            print("Not found")

    # Cancel Room
    elif  choice == "3":
        n = input("Enter room name: ").lower()

        if n == "single":
            if s1:
                s1 = False
                print("Cancelled")
            else:
                print("Not booked")

        elif n == "double":
            if s2:
                s2 = False
                print("Cancelled")
            else:
                print("Not booked")

        elif n == "deluxe":
            if s3:
                s3 = False
                print("Cancelled")
            else:
                print("Not booked")

        else:
            print("Not found")

    # Bill
    elif  choice== "4":
        n = input("Enter room: ").lower()
        d = int(input("Days: "))

        if n == "single":
            if s1:
                print("Bill =", p1 * d)
            else:
                print("Not booked")

        elif n == "double":
            if s2:
                print("Bill =", p2 * d)
            else:
                print("Not booked")

        elif n == "deluxe":
            if s3:
                print("Bill =", p3 * d)
            else:
                print("Not booked")

        else:
            print("Not found")

    # Exit
    elif  choice == "5":
        print("Thank you!")
        break

    else:
        print("Wrong choice")






