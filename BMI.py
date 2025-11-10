def bmi_calculator():
    weight = float(input("Enter your weight in kilograms: "))
    height = float(input("Enter your height in meters: "))

    bmi = weight / (height ** 2)

    print(f"Your BMI is: {bmi:.2f}")
    if bmi<18.5:
        print ("you are under weight")
    if 15.5<= bmi<=24.9:
        print ("you have underweight")
    if 25<=bmi<=29.9:
        print("you are overweight")    
    if bmi>= 30:
        print("you are obese")
bmi_calculator()