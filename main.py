import os

# Functions for Menus and Information

def display_menu():
    """
    Displays the main navigation menu for the application.
    """
    print("\n=========================================================")
    print("      RADIATION EMERGENCY PREPAREDNESS ASSISTANT")
    print("=========================================================")
    print("1. General Information on Radiation Emergencies")
    print("2. How to Prepare BEFORE an Emergency (Supply Kit)")
    print("3. Actions to Take DURING a Radiation Emergency")
    print("4. Actions to Take AFTER a Radiation Emergency")
    print("5. Take the Preparedness Quiz")
    print("6. Save Supply Kit Checklist to File")
    print("7. Exit")
    print("=========================================================")

def get_valid_choice():
    """
    Prompts the user for a menu choice and validates the input.
    Ensures the choice is a number between 1 and 7.
    """
    while True:
        choice = input("Please select an option (1-7): ")
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= 7:
                return choice
        print("Invalid input. Please enter a valid number between 1 and 7.")

def show_general_info():
    """
    Displays general information regarding radiation emergencies.
    """
    print("\n--- General Information ---")
    print("A radiation emergency may be intentional (e.g., a dirty bomb or nuclear attack)")
    print("or accidental (e.g., a nuclear power plant accident or transportation accident).")
    print("The three key concepts to protect yourself from radiation are:")
    print("  1. TIME: Limit your time exposed to the radiation.")
    print("  2. DISTANCE: Put as much distance between you and the source as possible.")
    print("  3. SHIELDING: Put heavy, dense materials between you and the source (like concrete).")

def show_preparation_tips(supplies_list):
    """
    Displays steps for how to prepare before an emergency, including a list of supplies.
    Takes a list of supplies as a parameter.
    """
    print("\n--- How to Prepare BEFORE an Emergency ---")
    print("Build an Emergency Supply Kit. At a minimum, you should have:")
    for item in supplies_list:
        print(f" - {item}")
    print("\nMake a Family Emergency Plan:")
    print(" - Determine a safe meeting location.")
    print(" - Identify emergency contacts (out-of-town).")
    print(" - Know your community's warning systems and evacuation routes.")

def show_during_emergency_steps():
    """
    Displays critical actions to take during a radiation emergency.
    """
    print("\n--- Actions to Take DURING a Radiation Emergency ---")
    print("GET INSIDE:")
    print(" - Close and lock all windows and doors.")
    print(" - Turn off fans, air conditioners, and forced-air heating units.")
    print(" - Go to the basement or the middle of the building. Radioactive material settles on the outside.")
    print("STAY INSIDE:")
    print(" - Stay put for at least 24 hours unless authorities provide other instructions.")
    print(" - If you were outside, carefully remove contaminated clothing and wash with soap and water.")
    print("STAY TUNED:")
    print(" - Listen to battery-operated radios or local alerts for official instructions.")

def show_after_emergency_steps():
    """
    Displays actions to take after the immediate threat has passed.
    """
    print("\n--- Actions to Take AFTER a Radiation Emergency ---")
    print(" - Continue listening to local authorities for information.")
    print(" - Do not consume food or water that may have been exposed to radioactive fallout.")
    print("   (Food in sealed containers like cans or jars is safe).")
    print(" - Seek medical treatment for unusual symptoms, but wait for official guidance ")
    print("   before leaving your shelter.")

# --- Functions for Quiz and File I/O ---

def take_quiz():
    """
    Administers a 3-question quiz to test the user's preparedness knowledge.
    Uses selection statements to grade the quiz.
    """
    score = 0
    print("\n--- Preparedness Quiz ---")
    
    # Question 1
    print("1. What are the three key concepts for radiation protection?")
    print("   A) Run, Hide, Fight")
    print("   B) Time, Distance, Shielding")
    print("   C) Stop, Drop, Roll")
    ans1 = input("Your answer (A, B, or C): ").upper()
    if ans1 == 'B':
        print("Correct!")
        score += 1
    else:
        print("Incorrect. The correct answer is B (Time, Distance, Shielding).")

    # Question 2
    print("\n2. If a radiation emergency occurs while you are outdoors, what should you do first?")
    print("   A) Drive away as fast as possible")
    print("   B) Get inside a sturdy building immediately")
    print("   C) Stay outside and watch the event")
    ans2 = input("Your answer (A, B, or C): ").upper()
    if ans2 == 'B':
        print("Correct!")
        score += 1
    else:
        print("Incorrect. The correct answer is B (Get inside).")
        
    # Question 3
    print("\n3. How long should you generally plan to stay inside after a nuclear event?")
    print("   A) Until you finish your snacks")
    print("   B) At least 24 hours (unless instructed otherwise)")
    print("   C) 1 hour")
    ans3 = input("Your answer (A, B, or C): ").upper()
    if ans3 == 'B':
        print("Correct!")
        score += 1
    else:
        print("Incorrect. The correct answer is B (At least 24 hours).")

    # Final Score Output
    print(f"\nYou scored {score} out of 3.")
    if score == 3:
        print("Excellent! You are well prepared.")
    elif score == 2:
        print("Good job, but consider reviewing the materials again.")
    else:
        print("Please review the emergency guidelines to improve your readiness.")

def save_checklist_to_file(supplies_list):
    """
    Writes the emergency supply list to a text file for the user to print or save.
    """
    filename = "Emergency_Checklist.txt"
    try:
        with open(filename, 'w') as file:
            file.write("Radiation Emergency Supply Checklist\n")
            file.write("======================================\n")
            for item in supplies_list:
                file.write(f"[ ] {item}\n")
        print(f"\nSuccess! Your checklist has been saved to '{filename}'.")
    except Exception as e:
        print(f"\nError saving file: {e}")

# Main Program Flow

def main():
    """
    The main driver of the application. Initializes variables and handles the main loop.
    """
    # List containing essential emergency supplies
    emergency_supplies = [
        "Water (one gallon per person per day for several days)",
        "Food (at least a three-day supply of non-perishable food)",
        "Battery-powered or hand crank radio and a NOAA Weather Radio",
        "Flashlight and extra batteries",
        "First aid kit",
        "Whistle (to signal for help)",
        "Dust mask (to help filter contaminated air)",
        "Plastic sheeting and duct tape (to shelter-in-place)"
    ]

    print("Welcome to the Radiation Emergency Preparedness Assistant!")
    
    # Main application loop
    while True:
        display_menu()
        choice = get_valid_choice()
        
        if choice == 1:
            show_general_info()
        elif choice == 2:
            show_preparation_tips(emergency_supplies)
        elif choice == 3:
            show_during_emergency_steps()
        elif choice == 4:
            show_after_emergency_steps()
        elif choice == 5:
            take_quiz()
        elif choice == 6:
            save_checklist_to_file(emergency_supplies)
        elif choice == 7:
            print("\nThank you for using the Preparedness Assistant. Stay safe!")
            break

if __name__ == "__main__":
    main()
