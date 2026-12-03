# BMI Calculator- BMI= weight (kg)/ height(m)^2

def BMI_Calculator(weight, height):
    BMI = weight / (height ** 2)
    
#classification using conditional statements
    if BMI < 18.5:
        category = "Underweight"
    elif 18.5 <= BMI <= 24.9:
        category = "Normal weight"
    elif 25.0 <= BMI <= 29.9:
        category = "Overweight"
    else: # bmi >= 30.0
        category = "Obese"
        
    return BMI, category

height=float(input("Enter your height(meter): "))
weight=float(input("Enter your weight(kg): "))


bmi_score, category = BMI_Calculator(weight, height)

print(f"BMI Score: {bmi_score:.2f}")
print(f"Classification: {category}")