#Acquire Principal Investment Value
fPrincipal_value = float(input('Enter the starting principal: '))

#Acquire Interest Rate
fRate = float(input('Enter the annual interest rate: '))
fRate = fRate / 100

#Acquire the amount of times per year is the interest compounded
fCompounded_interest = float(input('How many times per year is the interest compounded? '))

#Acquire the amount of years the money will be accuring interest
fYears = float(input('For how many years will the account earn interest? '))

#Calculate
fFuture_value = fPrincipal_value * (1 + fRate / fCompounded_interest)** (fCompounded_interest * fYears)

#Display the Results
print(f'At the end of {fYears:.0f} years you will have $', format(fFuture_value, ",.2f"))
