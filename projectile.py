import math
import numpy as np
import matplotlib.pyplot as plt
velocity = float(input("Enter the initial velocity (m/s):"))
angle=float(input("Enter the launch angle (degrees):"))
gravity = float(input("Enter gravity (m/s²): "))

if velocity <= 0 or angle < 0 or angle > 90:
    print("Invalid input.")
    exit()

flight_time = (2 * velocity * math.sin(math.radians(angle))) / gravity #How long is the ball in the air
maximum_height = (velocity ** 2 * math.sin(math.radians(angle)) ** 2) / (2 * gravity) #How high does it go
distance = (velocity ** 2 * math.sin(math.radians(2 * angle))) / gravity #How far does it travel before landing

times = np.linspace(0, flight_time, 100)

horizontal_velocity = velocity * math.cos(math.radians(angle))
x = horizontal_velocity * times

time_at_max_height = flight_time / 2
max_height_x = horizontal_velocity * time_at_max_height

y = velocity * math.sin(math.radians(angle)) * times - 0.5 * gravity * times**2

print("Flight time:", flight_time, "seconds")
print("Maximum height:", maximum_height, "meters")
print("distance travelled:", distance, "meters")

plt.plot(x, y)
#Maximum height 
plt.scatter(max_height_x, maximum_height)
plt.annotate(
    f"Maximum height: {maximum_height:.2f} m",
    (max_height_x, maximum_height)
)
#Starting point
plt.scatter(0, 0)
plt.annotate("Launch", (0, 0))

#Ending point
plt.scatter(distance, 0)
plt.annotate(
    f"Landing: {distance:.2f} m",
    (distance, 0)
)

plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Projectile Motion")
plt.grid()
plt.show()