temperature = int(input("Enter today's temperature in Celcius: "))

if temperature < 20:
    outfit = "jacket"
    print("It is cold today.")
    print("Wear a", outfit)
else:
    outfit = "t-shirt"
    print("It is warm today.")
    print("Wear a ", outfit)

    is_raining = input("Is it raining today? (yes/no):")

    if is_raining == "yes":
        print("Bring an umbrella with you.")

    wind_speed = int(input("Enter the wind speed in km/h:"))


    if wind_speed > 30:
        print("It is windy today.")
        print("Wear a windbreaker over your", outfit)
    else:
        print("It is breezy today.")
        print("No windbreaker needed over your", outfit)

    
    has_puddles = input("Are there puddles on the ground? (yes/no):")
    
    if has_puddles == "yes":
        shoes = "boots"
        print("The ground is wet today.")
        print("Wear",shoes, "to keep your feet dry.")
    else:
        shoes = "sneakers"
        print("The ground is dry today.")
        print("Wear", shoes, "for comfort.")

        print("")
        print("Weather Check Complete!")

        print("=====WEATHER OUTFIT PICKER=====")
        print("Temperature:", temperature)
        print("Raining:", is_raining)
        print("Outfit Chosen:", outfit)
        print("Wind Speed:", wind_speed)
        print("Shoes Choosen:", shoes)
        print("=========================")
