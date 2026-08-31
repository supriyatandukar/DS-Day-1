# Task 3.1: The Daily Step Tracker
# Scenario: A fitness app needs to calculate the total steps taken in a week and find the average.
# Instructions:

# Create a list of steps for 7 days:
# steps = [4000, 5000, 3000, 8000, 10000, 2000, 6000]
# Create a variable total_steps = 0.
# Loop: Iterate through the list. Add each day's steps to total_steps. Print:
# Day [X] : Steps [steps]
# After Loop: Calculate the average (total / 7) and print:
# Weekly Total: [Total]

steps = [4000, 5000, 3000, 8000, 10000, 2000, 6000]
total_steps = 0
day = 1

for i in steps:
    total_steps = total_steps + i
    print("Day", day,  ": Steps", i)
    day = day + 1

average = total_steps / 7

print("Weekly Total:", total_steps)
print("Average:", average)


# Task 4.1: The Infinite Gatekeeper
# Scenario: A security door requires a PIN code. It allows 3 attempts before locking out.

# # Instructions:
# Set a secret PIN: secret = 1234. Set attempts = 0.
# Start a while loop.
# Ask the user to Enter PIN. Increase attempts by 1.
# Conditions:
# If input matches secret: Print Access Granted, and break.
# If attempts reaches 3: Print System Locked and break.
# Else: Print Wrong PIN, try again.

secret = 1234
attempts = 0

while attempts < 3:
    pin = int(input("Enter PIN: "))
    attempts = attempts + 1

    if pin == secret:
        print("Access Granted")
        break

    elif attempts == 3:
        print("System Locked")

    else:
        print("Wrong PIN, try again.")



# Movie rec
movies = [
    {"name": "Interstellar", "genre": "sci-fi", "mood": "emotional", "rating": 8.7},
    {"name": "The Conjuring", "genre": "horror", "mood": "dark", "rating": 7.5},
    {"name": "Spirited Away", "genre": "fantasy", "mood": "wholesome", "rating": 8.6},
    {"name": "Gone Girl", "genre": "thriller", "mood": "dark", "rating": 8.1},
    {"name": "About Time", "genre": "romance", "mood": "emotional", "rating": 7.8}
]

genre = input("What genre are you in the mood for? ").lower()
mood = input("What mood are you looking for? ").lower()

found = False

for movie in movies:

    if movie["genre"] == genre and movie["mood"] == mood:
        print("\n🎬 Recommendation:", movie["name"])
        print("⭐ Rating:", movie["rating"])
        found = True

if found == False:
    print("\nNo perfect match found.")
    print("Maybe try another mood.")


# job app tracker
applications = []

while True:
    print("\n Job Application Tracker")
    print("1. Add application")
    print("2. View applications")
    print("3. Search by status")
    print("4. Show statistics")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        company = input("Company: ")
        position = input("Position: ")
        status = input("Status (Applied/Interview/Rejected): ")

        application = {
            "company": company,
            "position": position,
            "status": status
        }

        applications.append(application)

        print("Application added!")

    elif choice == "2":
        if len(applications) == 0:
            print("No applications yet.")

        else:
            print("\n--- Your Applications ---")

            for i, application in enumerate(applications, start=1):
                print(
                    i,
                    application["company"],
                    "-",
                    application["position"],
                    "-",
                    application["status"]
                )

    elif choice == "3":
        search_status = input("Enter status to search: ").lower()

        found = False

        for application in applications:
            if application["status"].lower() == search_status:
                print(
                    application["company"],
                    "-",
                    application["position"],
                    "-",
                    application["status"]
                )
                found = True

        if found == False:
            print("No applications found with that status.")

    elif choice == "4":
        total = len(applications)

        applied = 0
        interview = 0
        rejected = 0

        for application in applications:

            if application["status"].lower() == "applied":
                applied += 1

            elif application["status"].lower() == "interview":
                interview += 1

            elif application["status"].lower() == "rejected":
                rejected += 1

        print("\n--- Statistics ---")
        print("Total applications:", total)
        print("Applied:", applied)
        print("Interview:", interview)
        print("Rejected:", rejected)

    elif choice == "5":
        print("Goodbye! Good luck with your applications. 🫡")
        break

    else:
        print("Invalid choice. Try again.")



# fake news detector
headline = input("Enter a headline: ").lower()

score = 0

if "shocking" in headline:
    score += 1

if "secret" in headline:
    score += 1

if "100%" in headline:
    score += 1

if "you won't believe" in headline:
    score += 1

if "!!!" in headline:
    score += 1


print("\nSuspicion Score:", score, "/ 5")

if score <= 1:
    print("Probably normal.")

elif score <= 3:
    print("Suspicious headline.")

else:
    print("Highly suspicious headline!")