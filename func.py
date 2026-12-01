import time
from main import *

def displayName(name):
    return name.title()

def get_validName(prompt):
    while True:
        name = input(prompt).strip().title()
        if name:
            return name
        print("Error: please enter a name.")

def displayWorkshops(workshopOpt):
    tempCnt = 0
    for workshop in workshopOpt:
        tempCnt += 1
        print(f"{tempCnt}. {workshop}")

def selectWorkshop(workshopOpt):
    displayWorkshops(workshopOpt)
    while True:
        choice = input("Enter workshop number: ").strip()
        try:
            number = int(choice)
            if 1 <= number <= len(workshopOpt):
                return workshopOpt[number - 1]
        except ValueError:
            print("Invalid choice, please enter listed workshop #.")

def searchRegistration(registrations):
    name = get_validName("Enter student name: ")
    if name in registrations:
        print(f"Workshop: {registrations[name]}")
    else:
        print("Student not found.")

def checkIn(registrations, checked_in):
    name = get_validName("Enter student name: ")
    if name not in registrations:
        print("Student not found.")
    elif name in checked_in:
        print("This student is already checked in.")
    else:
        checked_in.add(name)
        print(f"{displayName(name)} checked in.")

def getMissing(registrations, checked_in):
    registeredNames = set(registrations.keys())
    return registeredNames.difference(checked_in) #(new) return a comparison value of registered to checked in

def view_attendanceReport(registrations, checked_in, workshopOpt):
    missing = getMissing(registrations, checked_in)
    print("\n======== Attendance Report ========")
    print(f"Registered students: {len(registrations)}")
    print(f"Checked in: {len(checked_in)}")
    print(f"Still waiting for: {len(missing)}")
    if missing:
        for name in sorted(missing):
            print(f"~ {displayName(name)}")
    else:
        print("Everyone is checked in!")
    
    print("\n======== Attendance by Workshop ========")
    workshopCnts = {}
    for workshop in workshopOpt:
        registered_forWorkshop = {
            name for name, assigned in registrations.items()
            if assigned == workshop
        }
        checked_inFor_workshop = registered_forWorkshop.intersection(checked_in) #returns a new set of items only found in all, or in this case both sets
        workshopCnts[workshop] = (
            len(registered_forWorkshop),
            len(checked_inFor_workshop)
        )

    for workshop, counts in workshopCnts.items():
        print(f"{workshop} ~ {counts[0]} registered, {counts[1]} checked in")

def remove_checkIn(checked_in):
    if not checked_in:
        print("There are no check-ins to remove.")
    else:
        removedName = checked_in.pop()
        print(f"Check-in removed for {displayName(removedName)}.")

def clear_checkIns(checked_in):
    while True:
        print("Are you sure you want to clear all check-ins?")
        answer = input("(yes/no)").strip().lower()
        if answer == "yes":
            checked_in.clear()
            print("All check-ins cleared.")
            return
        if answer == "no":
            print("Reset cancelled.")
            return
        print("Error: please enter yes or no.")

def registerStudent(registrations, workshopOpt):
    name = get_validName("Enter student name: ")
    if name in registrations:
        print("This student is already registered.")
        return

    workshop = selectWorkshop(workshopOpt)
    registrations[name] = workshop
    print(f"{displayName(name)} is registered for {workshop}.")

def changeWorkshop(registrations, workshopOpt):
    name = get_validName("Enter students name: ")
    if name not in registrations:
        print("Student not found.")
        return
    print(f"Current workshop: {registrations[name]}")
    registrations[name] = selectWorkshop(workshopOpt)
    print(f"{displayName(name)} is now registered for {registrations[name]}.")

def view_workshopCheck_ins(registrations, checked_in, workshopOpt):
    workshop = selectWorkshop(workshopOpt)
    registered_forWorkshop = {
        name for name, assigned in registrations.items()
        if assigned == workshop
    }
    checked_inFor_workshop = registered_forWorkshop.intersection(checked_in)
    print(f"\n======== {workshop} check-ins ========")
    print(f"Checked in: {len(checked_inFor_workshop)}")

    if checked_inFor_workshop:
        for name in sorted(checked_inFor_workshop):
            print(f"~ {displayName(name)}")
    else:
        print("Nobody has checked in for this workshop.")

def displayMenu():
    #main menu
    print("""
    ========== HACKATHON CHECK-IN ==========

    1. View Workshops
    2. Look Up a Registration
    3. Check In a Student
    4. View Attendance Report
    5. Remove One Check-In
    6. Clear All Check-Ins
    7. Register a New Student
    8. Change a Student's Workshop
    9. View Check-Ins for One Workshop
    10. Exit

    """)

def main():
    while True:
        displayMenu()
        choice = input("\nEnter your choice: ")
        try:
            choiceNumber = int(choice)
        except ValueError:
            print("Invalid choice. Please enter a listed number.")
            continue
        
        if choiceNumber == 1:
            displayWorkshops(workshops)
        elif choiceNumber == 2:
            searchRegistration(registrations)
        elif choiceNumber == 3:
            checkIn(registrations, checked_in)
        elif choiceNumber == 4:
            view_attendanceReport(registrations, checked_in, workshops)
        elif choiceNumber == 5:
            remove_checkIn(checked_in)
        elif choiceNumber == 6:
            clear_checkIns(checked_in)
        elif choiceNumber == 7:
            registerStudent(registrations, workshops)
        elif choiceNumber == 8:
            changeWorkshop(registrations, workshops)
        elif choiceNumber == 9:
            view_workshopCheck_ins(registrations, checked_in, workshops)
        elif choiceNumber == 10:
            print("Exiting..")
            time.sleep(1)
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")
        