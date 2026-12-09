from graphics import rectangle

l = float(input("Enter rectangle length: "))
b = float(input("Enter rectangle breadth: "))
print("Rectangle Area:", rectangle.area(l, b))
print("Rectangle Perimeter:", rectangle.perimeter(l, b))

from graphics import circle as c

r_circle = float(input("\nEnter circle radius: "))
print("Circle Area:", round(c.area(r_circle), 2))
print("Circle Perimeter:", round(c.perimeter(r_circle), 2))

from graphics.threeD_graphics.cuboid import area as a, perimeter as p

cl = float(input("\nEnter cuboid length: "))
cb = float(input("Enter cuboid breadth: "))
ch = float(input("Enter cuboid height: "))
print("Cuboid Surface Area:", a(cl, cb, ch))
print("Cuboid Perimeter:", p(cl, cb, ch))

from graphics.threeD_graphics.sphere import *

r_sphere = float(input("\nEnter sphere radius: "))
print("Sphere Surface Area:", round(area(r_sphere), 2))
print("Sphere Perimeter:", round(perimeter(r_sphere), 2)) 

