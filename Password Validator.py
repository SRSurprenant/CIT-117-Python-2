# Name: Stephen Surprenant
# Assignment: Password Validator
# Reflection: I liked how hard this assignment was and made me think critically. I experimented with a lot of string functions I've never used before.
# I struggled with formatting strings in order to search for certain criteria, and also my while loop searching for multiple of the same characters took me hours.
# I wanted to try and make this code run only in a single main() function, and keep a count of errors over making a function for each process of the password validation.
# Share exactly 2 things you learned on this assignment:
# I learned a lot about string manipulation and organizing different parts of a string.
# I learned a lot about indexing through a string and an array and using the any() function.

#Asking for Name Input
sNameSRS = str(input("Enter full name such as John Smith: "))

#Taking user input and getting their initials
sInitialsSRS = [initial[0] for initial in sNameSRS.split(" ")]

#Main Function
def main():

    #Input and variables
    iErrorCountSRS = 0
    sPasswordSRS = input("Enter a new password: ")
    iValueSRS = 1

    #Loop to check and make sure password is between 8 - 12 characters
    while iValueSRS > 0:
        if (len(sPasswordSRS) > 12) or (len(sPasswordSRS) < 8):
            print("Password must be between 8 and 12 characters.")
            iErrorCountSRS =+ 1
            break
        else:
            break

    #Loop to check for at least 1 lowercase letter
    while iValueSRS > 0:
        if any(letters.islower() for letters in sPasswordSRS):
            break
        else:
            print("Password must contain at least 1 lowercase letter.")
            iErrorCountSRS =+ 1
            break

    #Loop to check for at least 1 uppercase letter
    while iValueSRS > 0:
        if any(letters.isupper() for letters in sPasswordSRS):
            break
        else:
            print("Password must contain at least 1 uppercase letter.")
            iErrorCountSRS =+ 1
            break

    #Loop making sure the password doesn't start with Pass
    while iValueSRS > 0:
        sPassCheckSRS = sPasswordSRS.casefold()
        if sPassCheckSRS.startswith("pass"):
            print("Password can't start with Pass.")
            iErrorCountSRS =+ 1
            break
        else:
            break

    #Loop to check for at least 1 special character
    while iValueSRS > 0:
        lSpecialCharactersSRS = ["!", "@", "#", "$", "%", "^"]
        if any(special in sPasswordSRS for special in lSpecialCharactersSRS):
            break
        else:
            print("Password must contain at least 1 of these special characters: ! @ # $ % ^")
            iErrorCountSRS =+ 1
            break

    #Loop making sure user initials are not in the password
    while iValueSRS > 0:
        casefolded_initials = [initial.casefold() for initial in sInitialsSRS]
        if any(initial in sPasswordSRS for initial in casefolded_initials):
            print("Password must not contain user initials.")
            iErrorCountSRS =+ 1
            break
        else:
            break
    #Loop to make sure password contains at least 1 number
    while iValueSRS > 0:
        if any(number.isnumeric() for number in sPasswordSRS):
            break
        else:
            print("Password must contain at least 1 number.")
            iErrorCountSRS =+ 1
            break

    #Loop to make sure there are no duplicate characters while also keeping count
    while iValueSRS > 0:
        bool_repeatSRS = False
        sTextSRS = sPasswordSRS.lower()
        CountSRS = {}
        for char in sTextSRS:
            CountSRS[char] = CountSRS.get(char,0) + 1
        for char in CountSRS:
            if CountSRS[char] > 1:
                if bool_repeatSRS == False:
                    print("These characters appear more than once:")
                iErrorCountSRS =+ 1
                bool_repeatSRS = True
                print(char + ": " + str(CountSRS[char]) + " times")
        break

    #Loop to rerun the main function and ask for a new password if not valid
    while iValueSRS > 0:
        if iErrorCountSRS > 0:
            print()
            main()
        else:
            print("Password is valid and OK to use.")
            exit()

main()











