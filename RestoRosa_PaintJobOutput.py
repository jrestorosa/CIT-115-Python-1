#Import the Library you need
import math

#Determine if user inputs are numerically positive and > 0
def getFloatInput(prompt):
    while True:
        iUserInput = input(prompt)
        try:
            fAnswers = float(iUserInput)
            if fAnswers > 0:
                return fAnswers
            else:
                print('You must enter a numeric value greater than 0')
        
        except ValueError:#If user inputs anything other than a number
             print('You must enter a numeric value greater than 0')

#Calculate how many gallons of paint is needed, rounded up
def getGallonsOfPaint(fSquareFeet, fSqFtPerGallon):
    return int(math.ceil(fSquareFeet / fSqFtPerGallon))

#Calculate how many labor hours will it take
def getLaborHours(fHoursPerGallon, iGallonsOfPaint):
    return float(fHoursPerGallon * iGallonsOfPaint)

#Calculate how much it will cost for 'x' gallons of paint
def getPaintCost(iGallonsOfPaint, fPaintPrice):
    return float(iGallonsOfPaint * fPaintPrice)

#Calculate how much labor would cost 
def getLaborCost(fLaborHours, fLaborRatePerHour):
    return float(fLaborHours * fLaborRatePerHour)

#Determine which State the job is in for correct tax calculation
def getSalesTax(sState):
    if sState == 'CT':
        return .06
    elif sState == 'MA':
        return .0625
    elif sState == 'ME':
        return .085
    elif sState == 'NH':
        return .0
    elif sState == 'RI':
        return .07
    elif sState == 'VT':
        return .06
    else:
        return 0

#Display all calculated answers and the formatted outputs
def showCostEstimate(fSquareFeet, fPaintPrice, fSqFtPerGallon,
                     fHoursPerGallon, fLaborRatePerHour, sState, sLastName,
                     iGallons, fLaborHours, fPaintCost, fLaborCost,
                     fTaxRate, fTaxAmount, fTotalCost):

    #Display the results
    print(f'Gallons of paint: {iGallons}')
    print(f'Hours of labor: {fLaborHours:.1f}')
    print(f'Paint charges: ${fPaintCost:,.2f}')
    print(f'Labor charges: ${fLaborCost:,.2f}')
    print(f'Tax: ${fTaxAmount:,.2f}')
    print(f'Total cost: ${fTotalCost:,.2f}')
    
    #Create file name
    file_name = sLastName + '_PaintJobOutput.txt'
    
    #Write the output to the file for a .txt file
    with open(file_name, 'w') as output_file:
        output_file.write(f'Gallons of paint: {iGallons}' + '\n')
        output_file.write(f'Hours of labor: {fLaborHours:.1f}' + '\n')
        output_file.write(f'Paint charges: ${fPaintCost:,.2f}' + '\n')
        output_file.write(f'Labor charges: ${fLaborCost:,.2f}' + '\n')
        output_file.write(f'Tax: ${fTaxAmount:,.2f}' + '\n')
        output_file.write(f'Total cost: ${fTotalCost:,.2f}' + '\n')

    #Display that the file was created
    print(f'The file {file_name} was created.')

def main():
    #Ask for the users inputs for State and Last Name; Convert into strings
    sState = input('State job is in: ').upper()
    sLastName = input('Customer Last Name: ')

    #Ask for the input from the users and convert them into floats
    fSquareFeet = getFloatInput('Enter wall space in square feet: ')
    fPaintPrice = getFloatInput('Enter paint price per gallon: ')
    fSqFtPerGallon = getFloatInput('Enter feet per gallon of paint: ')
    fHoursPerGallon = getFloatInput('Enter labor hours per gallon: ')
    fLaborRatePerHour = getFloatInput('Labor charge per hour: ')

    #Assign the calculated inputs
    iGallons = getGallonsOfPaint(fSquareFeet, fSqFtPerGallon)
    fLaborHours = getLaborHours(fHoursPerGallon, iGallons)
    fPaintCost = getPaintCost(iGallons, fPaintPrice)
    fLaborCost = getLaborCost(fLaborHours, fLaborRatePerHour)

    #Calculate the total cost when applying state tax
    fTaxRate = getSalesTax(sState)
    fSubTotal = fPaintCost + fLaborCost
    fTaxAmount = fSubTotal * fTaxRate
    fTotalCost = fSubTotal + fTaxAmount

    #Display the results of the esitmate
    showCostEstimate(fSquareFeet, fPaintPrice, fSqFtPerGallon,
                     fHoursPerGallon, fLaborRatePerHour, sState, sLastName,
                     iGallons, fLaborHours, fPaintCost, fLaborCost,
                     fTaxRate, fTaxAmount, fTotalCost)


if __name__ == "__main__":
    main()
