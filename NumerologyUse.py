#Name: Stephen Surprenant
#Assignment: Numerology Classes
#Reflection: It was cool using a class with multiple functions and figuring out the logic to do the math with numerology along with functions calling to other ones.
#I struggled with the logic of making sure the different numerology was single digit & not greater than 9. What I did feels redundant and probably a simpler way.
#You could use classes with the Inter Planetary Weights Assignment. Code a class to have dictionary of the different factors, do math logic, and format your outputs as strings. Then your other python file
#just do input + validation, and store the file.
#I learned how to code a class with functions and call to them in another python file.
#I also learned about making a function to format your output to strings without using print over and over again like I usually do.

#Calling to class Numerology and Importing re for date validation
import Numerology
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

    #Setting variable to call to Numerology and running it
    sNumerologySRS = Numerology.Numerology(sNameSRS, sDOBSRS)
    print(sNumerologySRS)

main()







