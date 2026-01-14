class studentInfo:
    def __init__(self,name,grade):
        self.name=name
        self.grade=grade

    def display(self):
        print("student's name: ",self.name)
        print("students grade: ",self.grade)

obj1=studentInfo("aisha",9)
obj1.display()

class fruit:
    taste="sweet" #class variable

    def __init__(self,name,color):
        self.name=name
        self.color=color

apple=fruit('apple','red')
banana=fruit('banana','yellow')

print(apple.taste)
print(apple.name, apple.color)

print(banana.taste)
print(banana.name, banana.color)

class vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
    
bmw=vehicle(310,19)

print("bmw max speed: ",bmw.max_speed)
print("bmw mileage: ",bmw.mileage)

class parrot:
    #class attribute
    species = "bird"

    #instance attribute
    def __init__(self,name,age):
        self.name=name
        self.age=age

beau=parrot("beau",4)
peep=parrot("peep",3)

print(beau.name, beau.age)
print(peep.name, peep.age)
