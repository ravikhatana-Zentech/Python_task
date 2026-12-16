# Composition : Create Car containing an Engine object. Car should use composition instead of inheriting from Engine.
class Engin:
    def __init__(self,en_type):
        self.engin_type = en_type

    def start(self):
        print(f"{self.engin_type} starting...")

class car:
    def __init__(self,car_name,engin_type):
        self.car_name = car_name
        self.engin = Engin(engin_type)

    def start(self):
        self.engin.start()




# instance of car
c1 = car("Maruti Swift","DDIS")
c1.start()


# instance of Engin
e1 = Engin("Turbo")
e1.start()        