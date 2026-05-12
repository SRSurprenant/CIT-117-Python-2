#Name: Stephen Surprenant
#Assignment: Numerology Inheritance
#Reflection: I liked being able to implement a change without having to rewrite all the code over again using inheritance
# I struggled with the output, upon coding the new class and updating getters to properties, my life path description was raising errors
# It's a good way to add to a function without changing the original code, and is good for coders because using a single line can do a lot to a function over repetitive logic.
# I learned how to code a class using inheritance from another class
# I learned how to use @property function to clean up my code

#Setting class Numerology
class Numerology:

    #Setting up and storing Name and DOB and making sure it's encapsulated
    def __init__(self, sNameSRS, sDOBSRS):
        self.__sNameSRS = sNameSRS
        self.__sDOBSRS = sDOBSRS
        #Dictionary for all the letter values in Numerology
        self.dictLetterValuesSRS = {"A":1, "J":1, "S":1, "B":2, "K":2, "T":2, "C":3, "L":3, "U":3,
                                    "D": 4, "M":4, "V":4, "E":5, "N":5, "W":5, "F":6, "O":6, "X":6,
                                    "G":7, "P":7, "Y":7, "H":8, "Q":8, "Z":8, "I":9, "R":9}
    #Function to reduce number
    def __reduceNumber(self, iNumber):
        while (len(str(iNumber)) > 1):
            iNumber = (iNumber % 10) + (iNumber // 10)
        return iNumber

    #Rewritten now properties
    @property
    def Name(self):
        return self.__sNameSRS
    @property
    def Birthdate(self):
        return self.__sDOBSRS
    @property
    def Attitude(self):

        #Grabbing month indexes and day indexes to add them to total
        iMonthSRS = int(self.__sDOBSRS[0:2])
        iDaySRS = int(self.__sDOBSRS[3:5])
        iTotalSRS = iMonthSRS + iDaySRS
        return self.__reduceNumber(iTotalSRS)
    @property
    def BirthDay(self):

        #Grabbing first and last digit of their inputted birthday and add them together
        iFirstDigitSRS = int(self.__sDOBSRS[3])
        iSecondDigitSRS = int(self.__sDOBSRS[4])
        iTotalSRS = iFirstDigitSRS + iSecondDigitSRS
        return self.__reduceNumber(iTotalSRS)
    @property
    def LifePath(self):
        iTotalSRS = 0

        #Iterating through DOB, using .isdigit() to skip over -'s or /'s and adding all digits together
        for sNumSRS in self.__sDOBSRS:
            if sNumSRS.isdigit():
                iTotalSRS = iTotalSRS + int(sNumSRS)
        return self.__reduceNumber(iTotalSRS)
    @property
    def Personality(self):

        #Setting Vowels
        sVowelsSRS = "AEIOU"
        iTotalSRS = 0

        #Converting name to uppercase and checking if each letter is not a vowel, and then adding its value, otherwise skipping over it
        for sLetterSRS in self.__sNameSRS.upper():
            if sLetterSRS not in sVowelsSRS:
                iTotalSRS = iTotalSRS + self.dictLetterValuesSRS.get(sLetterSRS, 0)
        return self.__reduceNumber(iTotalSRS)
    @property
    def PowerName(self):

        #Adding soul number and personality number to get power name number
        iTotalSRS = self.Soul + self.Personality
        return self.__reduceNumber(iTotalSRS)
    @property
    def Soul(self):

        #Setting vowels again
        sVowelsSRS = "AEIOU"
        iTotalSRS = 0

        #Converting name to upper again and adding all letter values if they ARE vowels. Reducing if needed
        for sLetterSRS in self.__sNameSRS.upper():
            if sLetterSRS in sVowelsSRS:
                iTotalSRS = iTotalSRS + self.dictLetterValuesSRS.get(sLetterSRS,0 )
        return self.__reduceNumber(iTotalSRS)

#New class with updates calling back to original class
class NumerologyLifePathDetails(Numerology):

    #Constructor for class
    def __init__(self, sNameSRS, sDOBSRS):
        Numerology.__init__(self, sNameSRS, sDOBSRS)

    #Dictionary for descriptions and returning based on life path number
    def getLifePathDescription(self):
        dictLifePathDescriptionsSRS = {
            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher/Truth Seeker: Meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often an extrovert",
            6: "The Inner Child: Meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoy nature and water and alternative life paths",
            8: "The Executive: Gravitates to money and power",
            9: "The Humanitarian: Helps others and learns the hard way"}
        return dictLifePathDescriptionsSRS.get(self.LifePath)

    #Newly added property for life path description
    @property
    def LifePathDescription(self):
        return self.getLifePathDescription()

    # Function to return a string representation of the object and formatted for output
    def __str__(self):
        sOutputSRS = ""
        sOutputSRS = sOutputSRS + "Client Name: " + self.Name.upper() + "\n"
        sOutputSRS = sOutputSRS + "Client DOB: " + self.Birthdate + "\n"
        sOutputSRS = sOutputSRS + "Life Path: " + str(self.LifePath) + "\n"
        sOutputSRS = sOutputSRS + "Life Path Description: " + self.LifePathDescription + "\n"
        sOutputSRS = sOutputSRS + "Attitude: " + str(self.Attitude) + "\n"
        sOutputSRS = sOutputSRS + "Birthday: " + str(self.BirthDay) + "\n"
        sOutputSRS = sOutputSRS + "Personality: " + str(self.Personality) + "\n"
        sOutputSRS = sOutputSRS + "Power Name: " + str(self.PowerName) + "\n"
        sOutputSRS = sOutputSRS + "Soul: " + str(self.Soul)
        return sOutputSRS