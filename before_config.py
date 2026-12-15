import math
from CONFIG import DT, G, ENGINE, DRAG, STEER, MU, DOWNFORCE
def step(x, y, heading, speed, throttle, steer, dt):
    acceleration = throttle * 10# the pedal pushes the car forward
    drag = 0.0011*speed*speed# the air pushes back
    speed = speed+(acceleration - drag) * dt# what's left changes the speed
    grip = 1.4*(9.81+0.003*speed*speed)#1.4 is the tyres friciton , the 0.003*s*s is acting as downforce, 9.81 is the cars weight pushing down onto the road
    # also 9.81 per kg
    a_lat = speed * speed * steer * 0.1 #minicing lateral g's
    if a_lat > grip:
        a_lat = grip
        #later i will add what actually happens
    curvature = a_lat/(speed*speed)
    heading = heading+ curvature*speed*dt# driving round the circle turns the car
    x = x + speed*math.cos(heading) * dt# move in the direction we point
    y = y + speed*math.sin(heading) * dt
    return x, y, heading, speed, a_lat


x, y, heading, speed = 0.0, 0.0, 0.0, 0.0
dt = 0.05

for i in range(int(5/dt)):# 5 s flat out, straight
    x, y, heading, speed, a_lat = step(x, y, heading, speed, 1.0, 0.0, dt)
print("before the corner:", round(speed*3.6), "km/h")

for i in range(int(2/dt)):# 2 s, full left lock, still flat out
    x, y, heading, speed, a_lat = step(x, y, heading, speed, 1.0, 1.0, dt)
'''
g_force = speed*speed*0.1/9.81# sideways force in g: speed squared x curvature / 9.81
print("in the corner:", round(speed * 3.6),"km/h, turned", round(math.degrees(heading)),"degrees,",
      round(g_force),"g sideways")'''
print("in the corner:", round(speed * 3.6), "km/h, turned", round(math.degrees(heading)), "degrees,",
      round(a_lat / 9.81, 1), "g sideways, circle radius", round(speed * speed / abs(a_lat)), "m")
