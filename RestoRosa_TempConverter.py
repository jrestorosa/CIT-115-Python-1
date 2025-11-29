#Set Welcome Message
print("Welcome to Joseph's Temp Converter")
print("")

#Get User's Temp Information
fTemp_number = float(input('Enter a temperature: '))
sTemp_type = str(input('Is the temp F for Fahrenheit or C for Celsius? '))

#Validate User's Input
if sTemp_type != 'F' and sTemp_type != 'f' and sTemp_type != 'C' and sTemp_type != 'c':
    print('Enter a F or C')
    
#Convert F to C w/ Calculations
if sTemp_type == 'F' or sTemp_type == 'f':
    if fTemp_number <= 212:
        print(f'The Celsius equivalent is: {(5.0/9) * (fTemp_number - 32):.1f}')
    elif fTemp_number > 212:
        print('Temp cannot be > 212')
        
#Convert C to F w/ Calculations
elif sTemp_type == 'C' or sTemp_type == 'c':
    if fTemp_number <= 100:
        print(f'The Fahrenheit equivalent is: {((9.0/5.0) * fTemp_number) + 32:.1f}')
    elif fTemp_number > 100:
        print('Temp cannot be > 100')
