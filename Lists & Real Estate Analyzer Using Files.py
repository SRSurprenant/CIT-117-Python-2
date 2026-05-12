#Name: Stephen Surprenant
#Assignment: Real Estate and Files
#Reflection: I really liked how complex this assignment was and having to use multiple dictionaries and lists, and make a dictionary from elements in a list.
# I struggled with data validation, not sure if I did it efficiently. I also struggled with proper reading of lines and adding to my list (somehow got it to forever loop at a point) and then skipping the headers.
# I used a try and except that you provided to manually open the file, then a variable to skip over the headers, because that was the only way I got it to work, and then just looped line by line and stored them as is.
# I chose it because it seemed easiest to me, and was a way I understood.
# I used 3 dictionaries: For City, Zip, & Property Type and keeping their total prices key and valued to them.
#Share exactly 2 things you learned on this assignment:
# 1. I learned how to manually code a median function without using Python statistics module.
# 2. I learned how to import data from a .csv file into my program, add it to a list, and then parse through the list, do calculations and add data to other dictionaries and lists.

#Function to open file and import data into a list
def getDataInput():
    listSalesSRS = []

    #Try and Except provided by you to attempt to open file and read each line and import to list
    try:
        sFileInputSRS = open('RealEstateData.csv','r')

        #Random Variable to skip header
        sHeaderSRS = sFileInputSRS.readline()
        sRecInputSRS = sFileInputSRS.readline()

        #While loop to read each line, append it to list while getting rid of newlines
        while sRecInputSRS != '':
            listSalesSRS.append(sRecInputSRS.strip())
            sRecInputSRS = sFileInputSRS.readline()
        sFileInputSRS.close()
        return listSalesSRS
    except Exception as err:
        print("General error:" + format(err))

#Function to get Median
def getMedian(listPricesSRS):
    listPricesSRS.sort()
    iLengthSRS = len(listPricesSRS)

    #If entries in list is odd
    fRealMedian = 0.0
    if iLengthSRS % 2 == 1:
        fRealMedian = float(listPricesSRS[iLengthSRS // 2])
        return fRealMedian

    #Else if entries is even, take the 2 middles and average them
    else:
        fMedian1SRS = float(listPricesSRS[iLengthSRS // 2 - 1])
        fMedian2SRS = float(listPricesSRS[iLengthSRS // 2])
        fRealMedian = (fMedian1SRS + fMedian2SRS) / 2
        return fRealMedian

#Main Function
def main():

    #Setting up my list and dictionaries
    listRecordsSRS = getDataInput()
    listAllPricesSRS = []
    dictCityPriceSRS = {}
    dictZipPriceSRS = {}
    dictPropTypePriceSRS = {}

    #Splitting up strings on ,'s and setting blank variables and boolean check for error handling
    for sRecordSRS in listRecordsSRS:
        sColumnSRS = sRecordSRS.split(',')
        sCitySRS = ""
        sZipSRS = ""
        sPropTypeSRS = ""
        fPriceSRS = 0.0
        blnValidCheckSRS = True
        #Data Validation
        try:
            sCitySRS = str(sColumnSRS[1])
        except ValueError:
            print("Bad data to convert string on: ", sColumnSRS[1])
            blnValidCheckSRS = False
        try:
            sZipSRS = str(sColumnSRS[2])
        except ValueError:
            print("Bad data to convert string on: ", sColumnSRS[2])
            blnValidCheckSRS = False
        try:
            sPropTypeSRS = str(sColumnSRS[7])
        except ValueError:
            print("Bad data to convert string on: ", sColumnSRS[3])
            blnValidCheckSRS = False
        try:
            fPriceSRS = float(sColumnSRS[8])
        except ValueError:
            print("Bad data to convert float on: ", sColumnSRS[8])
            blnValidCheckSRS = False

        #If all data is valid, add to list and total up
        if blnValidCheckSRS:
            listAllPricesSRS.append(fPriceSRS)

            #Total of Cities
            dictCityPriceSRS[sCitySRS] = dictCityPriceSRS.get(sCitySRS, 0) + fPriceSRS
            #Total of Zip
            dictZipPriceSRS[sZipSRS] = dictZipPriceSRS.get(sZipSRS, 0 ) + fPriceSRS
            #Total of Property Type
            dictPropTypePriceSRS[sPropTypeSRS] = dictPropTypePriceSRS.get(sPropTypeSRS, 0) + fPriceSRS

    #Variables for min, max, sum, avg, and median of overall prices
    fMinimumSRS = min(listAllPricesSRS)
    fMaximumSRS = max(listAllPricesSRS)
    fSumSRS = sum(listAllPricesSRS)
    fAverageSRS = fSumSRS / len(listAllPricesSRS)
    fMedianSRS = getMedian(listAllPricesSRS)

    #Output formatted
    print('{:18}'.format("Minimum") + format(fMinimumSRS, "18,.2f"))
    print('{:18}'.format("Maximum") + format(fMaximumSRS, "18,.2f"))
    print('{:18}'.format("Sum") + format(fSumSRS, "18,.2f"))
    print('{:18}'.format("Avg") + format(fAverageSRS, "18,.2f"))
    print('{:18}'.format("Median") + format(fMedianSRS, "18,.2f"))
    print()
    print("Summary by Property Type:")
    for sPropTypeSRS, fPriceSRS in dictPropTypePriceSRS.items():
        print('{:18}'.format(sPropTypeSRS) + format(fPriceSRS, "18,.2f"))
    print()
    print("Summary by City:")
    for sCitySRS, fPriceSRS in dictCityPriceSRS.items():
        print('{:18}' .format(sCitySRS) + format(fPriceSRS,"18,.2f"))
    print()
    print("Summary by Zip:")
    for sZipSRS, fPriceSRS in dictZipPriceSRS.items():
        print('{:18}'.format(sZipSRS) + format(fPriceSRS, "18,.2f"))
main()