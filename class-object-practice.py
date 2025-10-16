import math

# Create class Circle
class Circle:
    def __init__(self, radius=1):
        self.__radius = radius

    # Method to get radius
    def getRadius(self):
        return self.__radius

    # Method to set new radius
    def setRadius(self, new_radius):
        if new_radius > 0:
            self.__radius = new_radius
        else:
            print("Radius must be positive!")

    # Method to calculate area
    def getArea(self):
        return math.pi * (self.__radius ** 2)

    # Method to calculate circumference
    def getCircumference(self):
        return 2 * math.pi * self.__radius


# Main section
if __name__ == "__main__":
    #enter radius
    radius_input = float(input("Enter the radius of the circle: "))

    # Create Circle object
    circle = Circle()
    circle.setRadius

    # Print area and circumference
    print(f"Area: {circle.getArea():.4f}")
    print(f"Circ: {circle.getCircumference():.4f}")
