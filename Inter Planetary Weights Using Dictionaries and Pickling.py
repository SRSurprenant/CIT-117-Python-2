#Name: Stephen Surprenant
#Assignment: Planetary Weights Dictionaries
#Relflection: I liked being able to use multiple dictionaries and coding error handling/input validation
# I struggled a lot with formatting and staying organized. Spent a lot of time trying to figure out using for loops to go into dictionaries.
# I liked working with both, they are very efficient, but for me was a tough learning curve.
#Share exactly two things you learned on this assignment:
#1. I learned how pickle works, and using a while true loop to search if file exists, along with error handling.
#2. I learned how to start with a blank dictionary, add keys and values, and search through with .items()
import pickle
#Main
def main():

    #Dictionary for all planet factors
    dictPlanetFactors = {"Mercury" : 0.38,
                         "Venus" : 0.91,
                         "our Moon" : 0.165,
                         "Mars" : 0.38,
                         "Jupiter" : 2.34,
                         "Saturn" : 0.93,
                         "Uranus" : 0.92,
                         "Neptune" : 1.12,
                         "Pluto" : 0.066}

    #Making blank dictionary for history
    dictPlanetHistory = {}

    #Attempting to open file to check history, otherwise moving on
    eofSRS = False
    try:
        input_fileSRS = open('ssPlanetaryWeights.db', 'rb')
        while not eofSRS:
            try:
                dictPlanetHistory = pickle.load(input_fileSRS)
            except EOFError:
                eofSRS = True
        input_fileSRS.close()
    except FileNotFoundError:
        pass

#Asking user if they want to see history
    #If 'y' prints all names and weight
    #If 'n' moves on
    #If anything but those, refers them back to enter y/n
    while True:
        try:
            sHistorySRS = input("Would you like to see the history y/n: ")
            if sHistorySRS.lower() == 'y':
                for user_name, weights  in dictPlanetHistory.items():
                    print(user_name + ", here are your weights on our Solar System's planets." )
                    for planet, weight in weights.items():
                        sPlanetWeightSRS = "Weight on " + planet + ":"
                        print('{:30}' .format(sPlanetWeightSRS) + format(weight, "10.2f"))
                break
            elif sHistorySRS.lower() == 'n':
                break
            else:
                print("Please enter y/n")
        except EOFError:
            pass

#Asking for input of name and weight. Using .title() to always have initials capitalized
    #If they just press enter exit code
    #If name is already present in history, ask for new one
    #Ask their weight, and validation for a number that can be turned into a float
    #Store Input into Dictionary
    #Output of their name and weights on different planets
    while True:
        sNameSRS = input("What is your name (enter key to quit): ")
        if sNameSRS == "":
            break
        sNameSRS = sNameSRS.title()
        if sNameSRS in dictPlanetHistory:
            print(sNameSRS + " is already in the history file. Enter a unique name.")
            continue
        try:
            fEarthWeightSRS = float(input("What is your weight: "))
        except ValueError:
            print("Please enter a valid weight.")
            continue
        dictPersonWeights = {}
        print(sNameSRS + ", here are your weights on our Solar System's planets.")
        for planet, factor in dictPlanetFactors.items():
            fNewWeightSRS = fEarthWeightSRS * factor
            dictPersonWeights[planet] = fNewWeightSRS
            sPlanetWeightSRS = "Weight on " + planet + ":"
            print('{:30}' .format(sPlanetWeightSRS) + format(fNewWeightSRS, "10.2f"))

        #Adding Inputs to History
        dictPlanetHistory[sNameSRS] = dictPersonWeights

#Saving History to ssPlanetaryWeight.db
    output_fileSRS = open('ssPlanetaryWeights.db' , 'wb')
    pickle.dump(dictPlanetHistory, output_fileSRS)
    output_fileSRS.close()
#Run Main Function
main()