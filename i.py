class student:
    grade=12
    print("hello I'm the student of grade",grade)
ob=student()
ob55=student()
class student:
    grade=12
    name="balaji"
    def introduction(self):
        print("Hiii I'm a student")
    def details(self):
        print("my name is",self.name)
        print("I study in grade",self.grade)
ob=student()
ob.introduction()
ob.details()
class cheetah:
    species="animal"
    def __init__(self,name,age):
        self.name=name
        self.age=age
max=cheetah("max",30)
kari=cheetah("kari",18)
print("max is a{}".format(max.species))
print("kari is also a{}".format(kari.species))
print("{}is{}years old".format(max.name,max.age))
print("{}is{}years old".format(kari.name,kari.age))