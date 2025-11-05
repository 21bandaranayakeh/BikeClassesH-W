# Object Oriented Programming
# Classes are the blueprint of an object

class Bike:
    #constructor - is a special function that will automatically assign all
    # the properties of the class its initial values
    def __init__(self, Name, Colour, Height, Type, Price, Speed):
        self.name = Name
        self.colour = Colour
        self.height = Height
        self.type = Type
        self.price = Price
        self.speed = Speed


    def ShowColour(self, colour):
        print('The colour of the {} is {}'.format(bike1.name, bike1.colour))

    def ShowType(self, type):
        print('The type of the {} is {}'.format(bike2.name, bike2.type))

    def ShowBike(self):
        print('Bike 2 is called {} \n its colour is {} \n its height is {} meters \n its type is a {} bike \n its price is £{} \n and its speed is {}mph'.format(bike2.name, bike2.colour, bike2.height, bike2.type, bike2.price, bike2.speed))



bike1 = Bike('Mongoose' ,'blue', 1.2, 'mountain', 1200, 25)
bike1.ShowColour('blue')

bike2 = Bike('Canyon', 'black', 1.1, 'sports', 1500, 30)
bike2.ShowType('sports')
bike2.ShowBike()
