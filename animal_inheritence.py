class animal:
    def init(self,name):
        self.name=name
    def eat(self):
        print(f"{self.name} is eating.")
class dog(animal):
    def bark(self):
        print(f"{self.name} is barking.")
class cat(animal):
    def meow(self):
        print(f"{self.name} is meowing.")
#Example usage
Dog=dog("Buddy")
Cat=cat("Whiskers")
Dog.eat()
Dog.bark()
Cat.eat()
Cat.meow()
