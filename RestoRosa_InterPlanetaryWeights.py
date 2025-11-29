#Gravity factors as named constants
fMERCURY_FACTOR = 0.38
fVENUS_FACTOR = 0.91
fMOON_FACTOR = 0.165
fMARS_FACTOR = 0.38
fJUPITER_FACTOR = 2.34
fSATURN_FACTOR = 0.93
fURANUS_FACTOR = 0.92
fNEPTUNE_FACTOR = 1.12
fPLUTO_FACTOR = 0.066

#Input user's name and weight
sName = input('What is your name: ')
fWeight = float(input('What is your weight: '))

#Multiply Earth weight by factors
fMercury_weight = fWeight * fMERCURY_FACTOR
fVenus_weight = fWeight * fVENUS_FACTOR
fMoon_weight = fWeight * fMOON_FACTOR
fMars_weight = fWeight * fMARS_FACTOR
fJupiter_weight = fWeight * fJUPITER_FACTOR
fSaturn_weight = fWeight * fSATURN_FACTOR
fUranus_weight = fWeight * fURANUS_FACTOR
fNeptune_weight = fWeight * fNEPTUNE_FACTOR
fPluto_weight = fWeight * fPLUTO_FACTOR

#Display the results
print(sName,"here are your weights on our Solar System's planets: ")
print( '{:20}'.format('Weight on Mercury: '), format(fMercury_weight, '10,.2f'))
print( '{:20}'.format('Weight on Venus: '), format(fVenus_weight, '10,.2f'))
print( '{:20}'.format('Weight on our Moon: '), format(fMoon_weight, '10,.2f'))
print( '{:20}'.format('Weight on Mars: '), format(fMars_weight, '10,.2f'))
print( '{:20}'.format('Weight on Jupiter: '), format(fJupiter_weight, '10,.2f'))
print( '{:20}'.format('Weight on Saturn: '), format(fSaturn_weight, '10,.2f'))
print( '{:20}'.format('Weight on Uranus: '), format(fUranus_weight, '10,.2f'))
print( '{:20}'.format('Weight on Neptune: '), format(fNeptune_weight, '10,.2f'))
print( '{:20}'.format('Weight on Pluto: '), format(fPluto_weight, '10,.2f'))
