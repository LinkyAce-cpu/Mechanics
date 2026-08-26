import math

velocity = float(input("state the speed at which the object is thrown upwards:"))
angle=float(input("state the angle at which the object is thrown upwards:"))
gravity = 9.81

flight_time = (2 * velocity * math.sin(math.radians(angle))) / gravity #How long is the ball in the air
maximum_height = (velocity ** 2 * math.sin(math.radians(angle)) ** 2) / (2 * gravity) #How high does it go
distance = (velocity ** 2 * math.sin(math.radians(2 * angle))) / gravity #How far does it travel before landing

print("Flight time:", flight_time, "seconds")
print("Maximum height:", maximum_height, "meters")
print("distance travelled:", distance, "meters")