#Name: Stephen Surprenant
#Assignment: SQL and Python
#Reflection: I see SQL in a lot of job descriptions, so I liked getting to try and get practice with it in Python.
#I struggled a lot with SQL Syntax, kept getting errors in some of my variables along with my reporting SQL statement. Formatting the output also took a little time.
#Decorators add more to function without altering the function itself. Decorators can help coders rather than use redundant loops, decorators can help keep code clean and easy.
#DDL statements are used to organize data, while DML statements allow you to alter the data. I used DDL statements when creating the tables, while DML was used to when I inserted the data
#into the tables along with using JOIN
#The SQL Select Joins work in my code by combining 3 different tables (Employee, Pay, and Social Security Min) into one output using a common field. Employee and Pay share employee_ID while
#Pay and SocialSecurityMin share year.
#I learned how to create multiple tables in SQL and how to join tables into a single output
#I learned a lot of SQL Syntax and how it is structured in Python

import sqlite3

def main():
    #Connecting to database and creating cursor prep
    dbConnectionSRS = sqlite3.connect("Retirement.db")
    dbCursorSRS = dbConnectionSRS.cursor()

    #Creating table for Employee only if it doesn't exist
    dbCursorSRS.execute("CREATE TABLE IF NOT EXISTS Employee(employee_ID integer , employee_name text)")

    #Creating table for Pay only if it doesn't exist
    dbCursorSRS.execute("CREATE TABLE IF NOT EXISTS Pay(employee_ID integer, year integer, earnings real)")

    #Creating table for Social Security Minimum if it doesn't exist
    dbCursorSRS.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin(year integer, minimum real)")

    #Counting data in Employee table
    dbCursorSRS.execute("SELECT COUNT(*) FROM Employee")
    iCountSRS = dbCursorSRS.fetchone()[0]

    #If table is empty insert data from Employee.txt, Pay.txt, and SocialSecurityMinimum.txt
    if iCountSRS == 0:

        #Open Employee.txt and skip headers
        fileEmployeeSRS = open("Employee.txt", "r")
        fileEmployeeSRS.readline()

        #Iterate through each line, and split at ,'s
        for sLineSRS in fileEmployeeSRS:
            sDataSRS = sLineSRS.strip().split("," )

            #Setting variables and insert into table Employee
            iEmployeeIDSRS = int(sDataSRS[0])
            sNameSRS = sDataSRS[1]
            sInsertStatement = f"INSERT INTO Employee(employee_ID, employee_name) VALUES({iEmployeeIDSRS}, '{sNameSRS}')"
            dbCursorSRS.execute(sInsertStatement)

        #Close File and Save
        fileEmployeeSRS.close()
        dbConnectionSRS.commit()

        #Open Pay.txt and skip headers
        filePaySRS = open("Pay.txt", "r")
        filePaySRS.readline()

        #Iterate through each line, and split at ,'s
        for sLineSRS in filePaySRS:
            sDataSRS = sLineSRS.strip().split(",")

            #Setting variables and insert into table Pay
            iEmployeeIDSRS = int(sDataSRS[0])
            iYearSRS = int(sDataSRS[1])
            iEarningsSRS = int(sDataSRS[2])
            sInsertStatement = f"INSERT INTO Pay(employee_ID, year, earnings) VALUES({iEmployeeIDSRS},{iYearSRS},{iEarningsSRS})"
            dbCursorSRS.execute(sInsertStatement)

        #Close file and save
        filePaySRS.close()
        dbConnectionSRS.commit()

        #Open SocialSecurityMinimum.txt and skip headers
        fileSocialSecurityMinSRS = open("SocialSecurityMinimum.txt","r")
        fileSocialSecurityMinSRS.readline()

        #Iterate through each line, and split at ,'s
        for sLineSRS in fileSocialSecurityMinSRS:
            sDataSRS = sLineSRS.strip().split(",")

            #Setting variables and insert into table SocialSecurityMin
            iYearSRS = int(sDataSRS[0])
            iMinimumSRS = int(sDataSRS[1])
            sInsertStatement = f"INSERT INTO SocialSecurityMin(year, minimum) VALUES({iYearSRS},{iMinimumSRS})"
            dbCursorSRS.execute(sInsertStatement)

        #Close file and save
        fileSocialSecurityMinSRS.close()
        dbConnectionSRS.commit()
    #SQL Statement to report Employee name, Pay, Earning, and Minimum and join all 3 files together
    sSQLSelectSRS = ("SELECT employee_name, Pay.year, earnings, minimum FROM Employee "
                     "JOIN Pay "
                     "ON Employee.employee_ID = Pay.employee_ID "
                     "JOIN SocialSecurityMin "
                     "ON Pay.year = SocialSecurityMin.year "
                     "ORDER BY employee_name")
    dbCursorSRS.execute(sSQLSelectSRS)

    #Getting all the records
    lstRecordsSRS = dbCursorSRS.fetchall()

    #Printing headers
    print(f"{'Employee Name':<20} {'Year':<5} {'Earnings':>15} {'Minimum':>15} {'Include':>5}")

    #Iterating through the records
    for sRecordSRS in lstRecordsSRS:
        sNameSRS = sRecordSRS[0]
        iYearSRS = sRecordSRS[1]
        iEarningsSRS = sRecordSRS[2]
        iMinimumSRS = sRecordSRS[3]

        #Checking if employee earnings is > or < Social Security Minimum
        if iEarningsSRS >= iMinimumSRS:
            sIncludeSRS = "Yes"
        else:
            sIncludeSRS = "No"

        #Output
        print(f"{sNameSRS:<20} "
              f"{iYearSRS:<5} "
              f"{iEarningsSRS:>15,.2f} "
              f"{iMinimumSRS:>15,.2f} "
              f"{sIncludeSRS:>1}")

    #Close the database
    dbConnectionSRS.close()
main()





