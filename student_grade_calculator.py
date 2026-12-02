name = input("Enter student name:")
sub1=int(input("Enter marks in Subject 1:"))
sub2=int(input("Enter marks in Subject 2:"))
sub3=int(input("Enter marks in Subject 3:"))
sub4=int(input("Enter marks in Subject 4:"))
sub5=int(input("Enter marks in Subject 5:"))
total = sub1+sub2+sub3+sub4+sub5
percentage=total/5
print("\n-----STUDENT RESULT-----")
print("Name:",name)
print("Total marks:",total)
print("Percentage:",percentage,"%")
if percentage>=90:
    print("Grade :A")
elif percentage>=75:
    print("Grade:B")
elif percentage>=60:
    print("Grade:C")
elif percentage>=40:
    print("Grade: D")
else:
    print("Grade:Fail")