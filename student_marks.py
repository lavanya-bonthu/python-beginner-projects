name=input("Enter student name:")
m1=float(input("Enter marks in subject1:"))
m2=float(input("Enter marks in subject2:"))
m3=float(input("Enter marks in subject3:"))
m4=float(input("Enter marks in subject4:"))
m5=float(input("Enter marks in subject5:"))
total=m1+m2+m3+m4+m5
average=total/5
print("\nStudent Name:",name)
print("Total Marks:",total)
print("Average Marks:",average)
if average>=40:
  print("Result:PASS")
else:
  print("Result:FAIL")
