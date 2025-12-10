#We are programming a grade analyzer

#Constants
cYES_UPPER= 'Y'
cYES_LOWER='y'
cNO_UPPER='N'
cNO_LOWER='n'


#Inputs from the User:
sUser_name=input('Please enter your name here: ')
iTest_1=int(input('Please enter Test score 1: '))
iTest_2=int(input('Please enter Test score 2: '))
iTest_3=int(input('Please enter Test score 3: '))
iTest_4=int(input('Please enter Test score 4: '))
print(f'These are the test scores for {sUser_name} : {iTest_1, iTest_2, iTest_3, iTest_4} ')
sDropped_grade=input('Would you like to drop the lowest test grade from the average calculations?: (y or n) ')

#Making sure that the test scores are above zero

if iTest_1<0 or iTest_2<0 or iTest_3<0 or iTest_4<0:
    print('Test scores must be >0 ')
    raise SystemExit
if sDropped_grade!=cYES_UPPER and sDropped_grade!=cYES_LOWER and sDropped_grade!=cNO_UPPER and sDropped_grade!=cNO_LOWER:
    print('Enter Y(y) or N(n) to Drop the Lowest Grade. ')
    raise SystemExit

#Finding the smallest value
if (sDropped_grade==cYES_UPPER) or (sDropped_grade==cYES_LOWER):
    if iTest_1<=iTest_2 and iTest_1<=iTest_3 and iTest_1<=iTest_4:
        fSmallest_grade=iTest_1
    elif iTest_2<=iTest_3 and iTest_2<=iTest_4:
        fSmallest_grade=iTest_2    
    elif iTest_3<=iTest_4:
        fSmallest_grade=iTest_3
    else: fSmallest_grade=iTest_4
    print(f'The smallest value is: {fSmallest_grade:,.1f} ')


#doing the averages with three
    iTotal_sum_tests=(iTest_1+iTest_2+iTest_3+iTest_4)
    fAverage_test_score=(iTotal_sum_tests-fSmallest_grade)/3
    print(f'The average test score with the lowest grade dropped for {sUser_name} is: {fAverage_test_score:,.1f} ')

#Average with 4 test scores
if (sDropped_grade==cNO_UPPER) or (sDropped_grade==cNO_LOWER):
    fAverage_test_score=(iTest_1+iTest_2+iTest_3+iTest_4)/4
    print(f'The average test score without a dropped test grade for {sUser_name} is: {fAverage_test_score:,.1f} ')

#Determining the Letter Grade for the Test Average 

if fAverage_test_score>=97.0:
    sletter_grade= 'A+ '
elif fAverage_test_score>=94.0:
    sletter_grade = 'A '
elif fAverage_test_score>=90.0:
    sletter_grade= 'A- '
elif fAverage_test_score>=87.0:
    sletter_grade= 'B+ '
elif fAverage_test_score>=84.0:
    sletter_grade= 'B '
elif fAverage_test_score>=80.0:
    sletter_grade= 'B- '
elif fAverage_test_score>=77.0:
    sletter_grade= 'C+ '
elif fAverage_test_score>=74.0:
    sletter_grade= 'C '
elif fAverage_test_score>=70.0:
    sletter_grade= 'C- '
elif fAverage_test_score>=67.0:
    sletter_grade= 'D+ '
elif fAverage_test_score>=64.0:
    sletter_grade= 'D '
elif fAverage_test_score>=60.0:
    sletter_grade= 'D- '
else: sletter_grade= 'F'
print(f'The letter grade for {sUser_name}\'s Test score average is: {sletter_grade} ')
 






    
