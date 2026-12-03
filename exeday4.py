def temperature_converter(temperature):
    try:
        prefix = temperature[0]
        value = float(temperature[1:])

        if prefix == "F":
            result = (value - 32) * 5 / 9
            print(f"{temperature} degrees Fahrenheit is converted to {result:.2f} degrees celsius")
        elif prefix == "C":
            result=value * 9 / 5 +32
            print(f"{temperature} degrees Celsius is converted to {result:.2f} degrees Fahrenheit")
        else:
            print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")
    except (IndexError, ValueError):
        print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")

temperature = input("Enter a temperature (e.g., F51 or C11): ")
temperature_converter(temperature)