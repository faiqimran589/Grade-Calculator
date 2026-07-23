obt_marks=int(input('Enter your otained marks :'))     #taking input from user
total_marks=int(input('Enter your total marks:'))
grades=(obt_marks/total_marks)*100
print(grades)
if grades > 90:                             #if-elif-else condition for calculating the grade
    print('You got A+ grade')
elif grades > 80 :
    print('You got A grade')
elif grades > 70 :
    print('You got B grade')
elif grades > 65 :
    print('You got C grade')
elif grades > 60 :
    print('You got D grades')
elif grades > 50 :
    print('You got E grade')
else:
    print('You have been failed')