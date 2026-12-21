weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))

if height > 0:
    bmi = weight / (height ** 2)
    print("BMI:", bmi)
else:
    print("Height must be greater than zero.")