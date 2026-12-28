cities = ["Pune", "Mumbai", "Delhi", "Chennai", "Nagpur",
          "Nashik", "Jaipur", "Kolkata", "Bangalore", "Hyderabad"]

temp = [23,54,67,98,43,67,23,86,87,90]

fahrenheit = list(map(lambda c:(c*9/5)+32, temp))
celcius = list(map(lambda f:(f-32)*9/5, temp))

for i in range(10):
    print(cities[i], ":", fahrenheit[i], "f")
for j in range(10):
    print(cities[j], ":", celcius[j], "c")