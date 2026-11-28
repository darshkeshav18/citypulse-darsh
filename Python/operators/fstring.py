# fstrings 
city = "Denmark"
temp = 28.5
# with fstring
print(f"The temperature in {city} is {temp} degrees Celsius.")
# without fstring
print("The temperature in " + city + " is " + str(temp) + " degrees Celsius.")
print("The temperature in {} is {} degrees Celsius.".format(city, temp))