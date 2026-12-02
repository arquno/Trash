age = int(input("Enter the age : "))
if age >= 80:
  print("SSenior")

elif age >= 60 and age < 80 :
  print("Senior")
elif age >=24 and age < 60 :
  print("younge")
elif age>= 16 and age < 24:
  print("Teen")
else :
  print("Baby")