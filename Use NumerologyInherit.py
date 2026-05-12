#Name: Stephen Surprenant
#Assignment: Numerology Inheritance
#Reflection: I liked being able to implement a change without having to rewrite all the code over again using inheritance
# I struggled with the output, upon coding the new class and updating getters to properties, my life path description was raising errors
# It's a good way to add to a function without changing the original code, and is good for coders because using a single line can do a lot to a function over repetitive logic.
# I learned how to code a class using inheritance from another class
# I learned how to use @property function to clean up my code

import NumerologyLifePathDetails
import re

#Using the date validation you provided
def isValidDate(DateToTest: str) -> bool:
    return bool(re.match(r'^\d{2}[-/]\d{2}[-/]\d{4}$', DateToTest))

#Main Function
def main():

    #While loop to ask for name and validate if they entered anything
    while True:
        sNameSRS = input("Enter Name: ")
        if sNameSRS == "":
            print("Please enter a valid name.")
            continue
        else:
            break

    #Asking for birthday and more of date validation you provided
    while True:
        sDOBSRS = input("Enter Birthday: ").strip()
        if sDOBSRS == "":
            print("Please enter a valid birthday using mm/dd/yyyy.")
            continue
        bValidDateSRS = isValidDate(sDOBSRS)
        if not bValidDateSRS:
            print("Invalid Birthday. Use mm/dd/yyyy.")
            continue
        else:
            break

    #Setting variable to call to NumerologyLifePathDetails and running it
    sNumerologySRS = NumerologyLifePathDetails.NumerologyLifePathDetails(sNameSRS, sDOBSRS)
    print(sNumerologySRS)

main()