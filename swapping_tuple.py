cars=("Honda","Ben","Volvo","Toyota","Tundra")
cars= list(cars)
cars[0],cars[4]= cars[4],cars[0]

print(cars)
cars[1],cars[3] = cars[3],cars[1]
print(cars, type(cars))