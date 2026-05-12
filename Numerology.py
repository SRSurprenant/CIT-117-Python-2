#Name: Stephen Surprenant
#Assignment: Numerology Classes
#Reflection: It was cool using a class with multiple functions and figuring out the logic to do the math with numerology along with functions calling to other ones.
#I struggled with the logic of making sure the different numerology was single digit & not greater than 9. What I did feels redundant and probably a simpler way.
#You could use classes with the Inter Planetary Weights Assignment. Code a class to have dictionary of the different factors, do math logic, and format your outputs as strings. Then your other python file
#just do input + validation, and store the file.
#I learned how to code a class with functions and call to them in another python file.
#I also learned about making a function to format your output to strings without using print over and over again like I usually do.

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
    #Coding all "getters"
    def getName(self):
        return self.__sNameSRS

    def getBirthdate(self):
        return self.__sDOBSRS

    def getAttitude(self):

        #Grabbing month indexes and day indexes to add them to total
        iMonthSRS = int(self.__sDOBSRS[0:2])
        iDaySRS = int(self.__sDOBSRS[3:5])
        iTotalSRS = iMonthSRS + iDaySRS

        #Validation that it is single digit and not > 9 by reducing to 0, convert total to str, iterate and add those two numbers again until valid
        while iTotalSRS > 9:
            iNumTotalSRS = 0
            for sNumSRS in str(iTotalSRS):
                iNumTotalSRS = iNumTotalSRS + int(sNumSRS)
            iTotalSRS = iNumTotalSRS
        return iTotalSRS

    def getBirthDay(self):

        #Grabbing first and last digit of their inputted birthday and add them together and check if it needs to be reduced
        iFirstDigitSRS = int(self.__sDOBSRS[3])
        iSecondDigitSRS = int(self.__sDOBSRS[4])
        iTotalSRS = iFirstDigitSRS + iSecondDigitSRS
        while iTotalSRS > 9:
            iNumTotalSRS = 0
            for sNumSRS in str(iTotalSRS):
                iNumTotalSRS = iNumTotalSRS + int(sNumSRS)
            iTotalSRS = iNumTotalSRS
        return iTotalSRS

    def getLifePath(self):
        iTotalSRS = 0

        #Iterating through DOB, using .isdigit() to skip over -'s or /'s and adding all digits together and reducing if needed
        for sNumSRS in self.__sDOBSRS:
            if sNumSRS.isdigit():
                iTotalSRS = iTotalSRS + int(sNumSRS)
        while iTotalSRS > 9:
            iNumTotalSRS = 0
            for sNumSRS in str(iTotalSRS):
                iNumTotalSRS = iNumTotalSRS + int(sNumSRS)
            iTotalSRS = iNumTotalSRS
        return iTotalSRS

    def getPersonality(self):

        #Setting Vowels
        sVowelsSRS = "AEIOU"
        iTotalSRS = 0

        #Converting name to uppercase and checking if each letter is not a vowel, and then adding its value, otherwise skipping over it. Reducing if needed
        for sLetterSRS in self.__sNameSRS.upper():
            if sLetterSRS not in sVowelsSRS:
                iTotalSRS = iTotalSRS + self.dictLetterValuesSRS.get(sLetterSRS, 0)
        while iTotalSRS > 9:
            iNumTotalSRS = 0
            for sNumSRS in str(iTotalSRS):
                iNumTotalSRS = iNumTotalSRS + int(sNumSRS)
            iTotalSRS = iNumTotalSRS
        return iTotalSRS

    def getPowerName(self):

        #Adding soul number and personality number to get power name number. Reducing if needed
        iTotalSRS = self.getSoul() + self.getPersonality()
        while iTotalSRS > 9:
            iNumTotalSRS = 0
            for sNumSRS in str(iTotalSRS):
                iNumTotalSRS = iNumTotalSRS + int(sNumSRS)
            iTotalSRS = iNumTotalSRS
        return iTotalSRS

    def getSoul(self):

        #Setting vowels again
        sVowelsSRS = "AEIOU"
        iTotalSRS = 0

        #Converting name to upper again and adding all letter values if they ARE vowels. Reducing if needed
        for sLetterSRS in self.__sNameSRS.upper():
            if sLetterSRS in sVowelsSRS:
                iTotalSRS = iTotalSRS + self.dictLetterValuesSRS.get(sLetterSRS,0 )
        while iTotalSRS > 9 :
            iNumTotalSRS = 0
            for sNumSRS in str(iTotalSRS):
                iNumTotalSRS = iNumTotalSRS + int(sNumSRS)
            iTotalSRS = iNumTotalSRS
        return iTotalSRS

    #Function to return a string representation of the object and formatted for output (Not sure if I did this right)
    def __str__(self):
        sOutputSRS = ""
        sOutputSRS = sOutputSRS + "Client Name: " + self.getName().upper() + "\n"
        sOutputSRS = sOutputSRS + "Client DOB: " + self.getBirthdate() + "\n"
        sOutputSRS = sOutputSRS + "Life Path: " + str(self.getLifePath()) + "\n"
        sOutputSRS = sOutputSRS + "Attitude: " + str(self.getAttitude()) + "\n"
        sOutputSRS = sOutputSRS + "Birthday: " + str(self.getBirthDay()) + "\n"
        sOutputSRS = sOutputSRS + "Personality: " + str(self.getPersonality()) + "\n"
        sOutputSRS = sOutputSRS + "Power Name: " + str(self.getPowerName()) + "\n"
        sOutputSRS = sOutputSRS + "Soul: " + str(self.getSoul() )
        return sOutputSRS