#Obtain the User's Deposit Amount, Interest Rate Percentage,
#and Number of Months, and Goal

#Obtain Deposit with a loop validation
while True:
    sInput1 = input('What is the Original Deposit (positive value): ')
    try:
        iDeposit = int(sInput1) #Convert input
        if iDeposit > 0:
            break
        else:
            print('Input must be a positive numeric value')

    #Inputs that are anything but numbers
    except ValueError:
        print('Input must be a positive numeric value')

#Obtain Interest Rate with validation
while True:
    sInput2 = input('What is the Interest Rate (positive value): ')
    try:
        fRate = float(sInput2) #Convert input
        if fRate > 0:
            break
        else:
            print('Input must be a positive numeric value')
            
    #Inputs that are anything but numbers            
    except ValueError: 
        print('Input must be a positive numeric value')

#Convert Interest Rate
fRate = fRate / 100

#Compute Monthly Rate
fMonthly_Rate = fRate / 12

#Obtain the Number of Months
while True:
    sInput3 = input('What is the Number of Months (positive value): ')
    try:
        iMonths = int(sInput3) #Convert input
        if iMonths > 0:
            break
        else:
            print('Input must be a positive numeric value')

    #Inputs that are anything but numbers
    except ValueError:
        print('Input must be a positive numeric value')

#Obtain the Goal
while True:
    sInput4 = input('What is the Goal Amount (can enter 0 but not negative): ')
    try:
        iGoal = int(sInput4) #Convert input
        if  iGoal >= 0:
            break
        else:
            print('Input must be 0 or greater')

    #Inputs that are anything but numbers
    except ValueError:
        print('Input must be 0 or greater') 

#Display Compound INterest for each of the Months
fBalance = iDeposit
for iMonth in range(1,iMonths + 1):
    fInterest = fBalance * fMonthly_Rate
    fBalance += fInterest
    print(f'Month: {iMonth}  Account Balance is: ${fBalance:,.2f}')

#Determine How Many Months to Reach Goal
iMonths_Goal = 0
fBalance = iDeposit
while fBalance < iGoal:
    fInterest = fBalance * fMonthly_Rate
    fBalance += fInterest
    iMonths_Goal += 1

#Display How Many Months to Goal if Needed
if iMonths_Goal > 0:
    print(f'It will take: {iMonths_Goal:,} months to reach the goal of ${iGoal:,.2f}')
