#Get the Name of the User.
sName = str(input('Name of the person we are calculating the grades for: '))

#Have User Input Test Scores.
iTest1 = int(input('Test 1: '))
iTest2 = int(input('Test 2: '))
iTest3 = int(input('Test 3: '))
iTest4 = int(input('Test 4: '))

#Determine if User is Dropping the Lowest Grade.
sDrop = str(input('Do you wish to Drop the Lowest Grade Y or N? '))

#Validate User's Input.
if sDrop != 'Y' and sDrop != 'N': #or #if sDrop not in ["Y","N"]:#
    print('Enter Y or N to Drop the Lowest Grade.')
    exit()

#Validate that Test Scores are Greater than 0.
if iTest1 < 0 or iTest2 < 0 or iTest3 < 0 or iTest4 < 0:
    print('Test scores must be greater than 0')
    exit()

#Determine Which Test Score is Lowest Without Using "min()" or "Lists".
if sDrop == 'Y':
    if iTest1 <= iTest2 and iTest1 <= iTest3 and iTest1 <= iTest4:
        fAverage = float((iTest2 + iTest3 + iTest4) / 3)
    elif iTest2 <= iTest1 and iTest2 <= iTest3 and iTest2 <= iTest4:
        fAverage = float((iTest1 + iTest3 + iTest4) / 3)
    elif iTest3 <= iTest1 and iTest3 <= iTest2 and iTest3 <= iTest4:
        fAverage = float((iTest1 + iTest2 + iTest4) / 3)
    else:
        fAverage = float((iTest1 + iTest2 + iTest3) / 3)

else: #Calculate User's Test Scores if Not Dropping the Lowest Score.
    fAverage = float((iTest1 + iTest2 + iTest3 + iTest4) / 4)

#Determine Letter Grade based on Average Score.
if fAverage >= 97.0:
    sLetter_Grade = "A+"
elif fAverage >= 94.0:
    sLetter_Grade = "A"
elif fAverage >= 90.0:
    sLetter_Grade = "A-"
elif fAverage >= 87.0:
    sLetter_Grade = "B+"
elif fAverage >= 84.0:
    sLetter_Grade = "B"
elif fAverage >= 80.0:
    sLetter_Grade = "B-"
elif fAverage >= 77.0:
    sLetter_Grade = "C+"
elif fAverage >= 74.0:
    sLetter_Grade = "C"
elif fAverage >= 70.0:
    sLetter_Grade = "C-"
elif fAverage >= 67.0:
    sLetter_Grade = "D+"
elif fAverage >= 64.0:
    sLetter_Grade = "D"
elif fAverage >= 60.0:
    sLetter_Grade = "D-"
else:
    sLetter_Grade = "F"

#Display the Outputs.
print(f'{sName} test average is: {(fAverage):.1f}')
print(f'Letter Grade for the test is: {sLetter_Grade}')
