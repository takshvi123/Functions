def rectangle(length, width):
    return length * width
def square(side):
    return side * side
def circle(radius):
    pi = 3.14159
    return pi * radius * radius
print("Choose a shape to calculate area:")
print("1. Rectangle")
print("2. Square")
print("3. Circle")
choice = input("Enter the number of your choice: ")
if choice == '1':
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = rectangle(length, width)
    print(f"The area of the rectangle is: {area}")
elif choice == '2':
    side = float(input("Enter the side length of the square: "))
    area = square(side)
    print(f"The area of the square is: {area}")
elif choice == '3':
    radius = float(input("Enter the radius of the circle: "))
    area = circle(radius)
    print(f"The area of the circle is: {area}")
else:
    print("Invalid choice.")