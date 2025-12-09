#Real Estate Analyzer
#Validate Loop and Error Handling
def getFloatInput(sPrompt):
    while True:
        sUserInput = input(sPrompt)
        try:
            fAnswer = float(sUserInput)
            if fAnswer > 0:
                return fAnswer
           
        except ValueError:
            print('Input a number that is greater than 0.')
            print('')
            
#Function to Calculate the Median of Sorted List
def getMedian(lstSales):
    iCount = len(lstSales)
    if iCount % 2 == 1: #Odd
        return lstSales[iCount//2]
    else: #Even
        fMid1 = lstSales[iCount//2 - 1]
        fMid2 = lstSales[iCount//2]
        return (fMid1 + fMid2) / 2
    
        

#Run the Program
def main():
    print('REAL ESTATE ANALYZER')
   #Create List
    lstSales = []
    #Use While True Loop to Initiate Validation
    while True:
        #Get Valid Sales Price
        fPropertyValue = getFloatInput('Enter property sales value: ')
        #Append to List
        lstSales.append(fPropertyValue)
        
        #Inner Loop for Y/N Validation
        while True:
            sResponse = input('Enter another value? Y or N:')
            sResponse = sResponse.upper()
            if sResponse == 'Y':
                break #Continue to Next Sales Entry
            elif sResponse == 'N':
                break #Display Results Afterwards
        if sResponse == 'N':
            break #Display Results
        
    lstSales.sort() #Ascending
    #List x Amount of Properties in Order
    for i, fValue in enumerate(lstSales, start=1):
        print(f'Property {i}: ${fValue:>13,.2f}')
    #Find Minimum
    fMin = min(lstSales)
    print(f'Minimum:     ${fMin:>15,.2f}')
    
    #Find Maximum
    fMax = max(lstSales)
    print(f'Maximum:     ${fMax:>15,.2f}')
    
    #Find Total
    fTotal = sum(lstSales)
    print(f'Total:       ${fTotal:>15,.2f}')
    
    #Find Average
    fAverage = fTotal / len(lstSales)
    print(f'Average:     ${fAverage:>15,.2f}')
    
    #Find Median
    fMedian = getMedian(lstSales)
    print(f'Median:      ${fMedian:>15,.2f}')
    
    #Find Commission
    fCommission = fTotal * 0.03
    print(f'Commission:  ${fCommission:>14,.2f}')
   
if __name__ == "__main__":
    main()
