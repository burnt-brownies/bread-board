from datetime import datetime
import json

try:
    with open('log.json', 'r') as f:
        entries = json.load(f)
except FileNotFoundError:
    entries = []

try:
    with open('starter.json', 'r') as f:
        starter = json.load(f)
except FileNotFoundError:
    starter = {}

# starter = {} # intialising the dictionary here, as if we don't initialise, it will dissapear everytime the loop repeats, hence putting it here so it persists
# entries = [] # intialising as a list because unlike starter, we'll have multiple entries over time for each day, so we need a list of entries and not just a dict
# updated this above, if we find a json log file, load it in entries, if not intialise an empty entry

while True:
    print("\n Sourdough Logbook (I'm just practicing Python)")
    print("\t1. Start new starter")
    print("\t2. Log a feeding")
    print("\t3. View full log")
    print("\t4. Quit")

    choice = input("Pick an option: ")

    if choice == "1":
        
        print("Starting a new starter. What could possibly go wrong?")

        name = input("Name your starter (because \"flour and water\" is a bit boring): ")
        start_date = input("Start date?: ")
        print(f"Great!! Starter '{name}' created on {start_date}.")

        starter = {
            "name" : name,
            "start_date" : start_date
        }
        # print(starter)

        with open('starter.json', 'w') as f:
            json.dump(starter, f)

    elif choice == "2":
        print("Logging a feeding. The microbes thank you for your service.")

        print("\nActivity rating guide:")
        print("\t1. No activity")
        print("\t2. Tiny bubbles(the same bubbles that were there when I fed it)")
        print("\t3. Little more new bubbles")
        print("\t4. many bubbles(bubbled kinda starting to go crazy)")
        print("\t5. Veryyyyy bubbly, no rise tho")
        print("\t6. Slight rise")
        print("\t7. Good rise(not doubled yet tho)")
        print("\t8. Doubled")
        print("\t9. Tripled in size, but fallen back to double")
        print("\t10. Peakkk")

        activity = input("\nHow active is your starter today? (1–10): ")
        notes = input("Any observations/notes? (Optional): ")

        now = datetime.now()
        date = now.strftime("%d-%m-%Y")
        time = now.strftime("%I:%M %p")   

        confirm = input(f"Feeding time recorded as {time}, is this correct? (y/n): ")
        if confirm == 'n':
            time = input("Enter feeding time: ")

        entries.append({
            "activity" : activity,
            "notes" : notes,
            "date" : date,
            "time" : time,
            "day" : len(entries) + 1
        })

        with open('log.json', 'w') as f:
            json.dump(entries, f)
            # opens log.json, in write mode (creates if it doesn't exist, overwrites if it does), json.dump - converts python list into json format and writes it into the file
    elif choice == "3":
        print("Retrieving evidence of your sourdough obsession...")

        print(f"Starter: {starter['name']}")
        for entry in entries:
            print(f"\nDay {entry['day']}")
            print(f"Date {entry['date']}")
            print(f"Activity: {entry['activity']}")
            print(f"Notes: {entry['notes']}")
            print(f"Time Fed: {entry['time']}")
            print("-" * 30)

    elif choice == "4":
        print("Exiting before the starter demands another feeding.")
        break
    else:
        print("That wasn't on the menu, chef.")