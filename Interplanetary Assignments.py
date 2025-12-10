#Creating the Named Constants
fMERCURY=0.38
fVENUS=0.91
fMOON=0.165
fMARS=0.38
fJUPITER=2.34
fSATURN=0.93
fURANUS=0.92
fNEPTUNE=1.12
fPLUTO=0.066

#Naming the variables
sperson_name=input('What is your name? ')
#Changing the string number to an actual number
fperson_weight=float(input('How much do you weigh on Planet Earth? '))
#
print(f'{sperson_name}, here are the weights on our Solar System\'s planets: ')

#calculating the weights for each planet
#Planet variable 1
fmercury_person_weight=fperson_weight*fMERCURY
print(f'{'Weight on Mercury:':35s}{fmercury_person_weight:>10,.2f}')
#Planet variable 2
fvenus_person_weight=fperson_weight*fVENUS
print(f'{'Weight on Venus:':35s}{fvenus_person_weight:>10,.2f}')
#Planet variable 3
fmoon_person_weight=fperson_weight*fMOON
print(f'{'Weight on Moon:':35s}{fmoon_person_weight:>10,.2f}')
#Planet variable 4
fmar_person_weight=fperson_weight*fMARS
print(f'{'Weight on Mars:':35s}{fmar_person_weight:>10,.2f}')
#Planet variable 5
fjupiter_person_weight=fperson_weight*fJUPITER
print(f'{'Weight on Jupiter:':35s}{fjupiter_person_weight:>10,.2f}')
#Planet variable 6
fsaturn_person_weight=fperson_weight*fSATURN
print(f'{'Weight on Saturn:':35s}{fsaturn_person_weight:>10,.2f}')
#Planet variable 7
furanus_person_weight=fperson_weight*fURANUS
print(f'{'Weight on Uranus:':35s}{furanus_person_weight:>10,.2f}')
#Planet variable 8
fneptune_person_weight=fperson_weight*fNEPTUNE
print(f'{'Weight on Neptune:':35s}{fneptune_person_weight:>10,.2f}')
#Planet variable 9
fpluto_person_weight=fperson_weight*fPLUTO
print(f'{'Weight on Pluto:':35s}{fpluto_person_weight:>10,.2f}')



