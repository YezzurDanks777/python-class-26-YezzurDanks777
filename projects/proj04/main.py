# Sergio Ortiz
# 12.13.2026
# CS 31
# Human Mission to Nibiru



# Introduction

def introduction():
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("            MISSION TO NIBIRU")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("Welcome Master Jedi")
    print("Your mission to Nibiru will commence after you enter in the following data")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)


# Number of Crew check

def crew_check():
    while True:
        try:
            jedi_knights = int(input("\nHow many Jedi Knights are on the ship? "))

            if 2 <= jedi_knights <= 7:
                print("\nNumbers of Jedi Knights Confirmed")
                print("Number of Jedi Knights: ", jedi_knights)
                return True
            else:
                print("You need at least 2 Jedi Knights and no more than 7")

        except ValueError:
            print("Please enter a valid number.")

# Launch simulation


def launch():
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("              SHIP DEPARTURE")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print(" 10, 9, 8, 7, 6, 5, 4, 3, 2, 1...LIFTOFF!!!")
    print("Goodluck on your exploration Master Jedi")


# Calculates the days to Nibiru


def space_travel():
    total_days = 180
    days_traveled = 0

    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("             Expedition to Nibiru")
    print("Your trip will take 180 days.")

    while days_traveled < total_days:
        remaining = total_days - days_traveled

        print("\nDays already traveled: ", days_traveled)
        print("Days remaining: ", remaining)

        try:
            days = int(input("How many more days have you traveled? "))

            if days <= 0:
                print("Enter a number greater than zero.")

            elif days > remaining:
                days_traveled = total_days

            else:
                days_traveled += days

        except ValueError:
            print("Please enter a valid number.")

    print("\nNibiru Approaching!")
    print("Your ship has reached Nirbirus orbit!")
    return True

# Nibiru Landing


def nibiru_landing():
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("             Nibiru Landing")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)

    while True:
        landing = input("\nDid your ship land successfully? yes/no: ").lower().strip()

        if landing == "yes":
            print("   Welcome to Planet Nibiru Master Jedi")
            print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
            return True

        elif landing == "no":
            print("\nYou almost crashed dumbass, try again!")

        else:
            print("Enter yes or no.")

# Interactive Nibiru exploration



def explore_nibiru():
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("             Nibiru Exploration")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)

    activities = ["Collect soil samples",
                  "Take the Annunaki Kings Daughter on a Date",
                  "Harvest Nibiru Mushrooms",
                  "Meditate with the Annunaki Master Shaman"]

    while len(activities) > 0:
        print("\nChoose an exploration activity: ")

        for i in range(len(activities)):
            print(str(i + 1) + ". " + activities[i])

        print(str(len(activities) + 1) + ". Finishing exploring")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == len(activities) + 1:
                print("\nYou have finished exploring Nibiru")
                break

            elif 1 <= choice <= len(activities):

                selected = activities.pop(choice - 1)

            

                if selected == "Collect soil samples":
                    print("You collected soil samples!")
                    print("Now we can cultivate Nibiru agriculture!")

                elif selected == "Take the Annunaki Kings Daughter on a Date":
                    print("You took Princess Ziana on date...Nice 👍!")
                    print("I think she liked you 👍!")

                elif selected == "Harvest Nibiru Mushrooms":
                    print("You harvested some beautiful Nibiruan mushrooms!")
                    print("These are worth a fortune on Earth")

                elif selected == "Meditate with the Annunaki Master Shaman":
                    print("You meditated with Zouie Zonnie!")
                    print("You both disappeared while transcending, shocking the students!")

                print("\nThis task has been completed.")

            else:
                print("\nAlready completed. Please select an uncompleted activity")

        except ValueError:
            print("\nPlease enter a valid number.")

    if len(activities) == 0:
        print("\nYou and your crew have completed every task!")

    print("Preparing for the return expedition...")


# Leaving Nibiru simulation


def leave_nibiru():
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("             Leaving Nibiru")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)

    while True:
        answer = input("\nIs your ship ready to leave Nibiru? yes/no: ").lower().strip()

        if answer == "yes":
            print("\nPreparing for liftoff...5...4...3...2...1")
            print("LIFTOFF!")
            print("Your leaving Nibiru's atmosphere")
            return True

        elif answer == "no":
            print("\nYour ship needs more preparation.")

        else:
            print("Please enter yes or no.")


# Journey back to earth, Calculates days back.

def earth_traveled():
    total_days = 180
    days_traveled = 0

    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("          Journey Back To Earth")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("Your return trip will take 180 days.")

    while days_traveled < total_days:
        remaining = total_days - days_traveled

        print("\nDays already traveled: ", days_traveled)
        print("Days remaining: ", remaining)

        try:
            days = int(input("How many more days have you traveled? "))

            if days <= 0:
                print("Enter a number greater than zero.")

            elif days > remaining:
                days_traveled = total_days

            else:
                days_traveled += days

        except ValueError:
            print("Please enter a valid number.")

    print("\nEntering Earths atmosphere!")
    print("Your ship is preparing for landing!")
    return True


# Earth Landing

def earth_landing():
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
    print("             Earth Landing")
    print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)

    while True:
        landing = input("\nDid your ship land successfully? yes/no: ").lower().strip()

        if landing == "yes":
            print("\nYou have landed successfully")
            print("You and your crew have made it back safely")
            return True

        elif landing == "no":
            print("\nYou almost crashed dumbass... try again!")

        else:
            print("Please enter yes or no.")



# Main function to run the whole program

def main():
    introduction()

    if crew_check():

        launch()

        if space_travel():

            if nibiru_landing():

                explore_nibiru()

                if leave_nibiru():

                    if earth_traveled():

                        if earth_landing():

                            print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
                            print("           Mission Completed!!!")
                            print(("\U0001F47D "  "\U0001F47E "  "\U0001F6F8 ") * 7)
                            print("Congratulation Master Jedi")
                            print("Your mission was a complete success")
                            print("Now give me 100 push-ups and collect reward")

        print("\nMission Program Completed.")

#Starts the program
main()

    
            
    

                
    

