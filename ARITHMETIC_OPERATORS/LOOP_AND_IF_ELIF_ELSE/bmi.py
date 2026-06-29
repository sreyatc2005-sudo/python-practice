weight = int(input("enter weight in kg:"))
height = int(input("enter height in cm:"))
m_inheight = height/100
bmi = weight/(m_inheight**2) 
if bmi<18.5:
    print("underweight")
elif bmi<25:
    print("normal")
elif bmi<30:
    print("overwight")
else:
    print("obese")
print("bmi=",bmi)
