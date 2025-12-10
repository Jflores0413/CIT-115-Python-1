#constants
cCEL_MAX_TEMP=100
cFAH_MAX_TEMP=212
cF='F'
cC='C'
cf='f'
cc='c'

print('Welcome to Flores\' Temp Convertor. ')

#Get the Temperature
ffuser_temperature=float(input('Please enter the temperature here: '))

#Define what type of temperature it is
sdegree_type=(input('Is the temperature that was put in for Fahrenheit or Celcius?: '))

#If user chooses Fahrenheit(F or f)
if sdegree_type=='F' or sdegree_type=='f':
    if ffuser_temperature>cFAH_MAX_TEMP:
        print('Temperature cannot be>212 ')
    else: ffah_to_cel=((5.0/9.0)*(ffuser_temperature-32))
    print(f'The Celcius equivalent would be: {ffah_to_cel:,.1f} ')

#If the user chooses Celcius (C or c)
elif sdegree_type=='C' or sdegree_type=='c':
    if ffuser_temperature>cCEL_MAX_TEMP:
        print('Temperature cannot be>100 ')
    else: fcel_to_fah=((9.0/5.0)*(ffuser_temperature)+32)
    print(f'The Fahrenheit equivalent would be: {fcel_to_fah:,.1f} ')

#If user does not choose either Fs or Cs, will display this message
else: print('Please choose between Fahrenheit or Celcius, thank you. ')
