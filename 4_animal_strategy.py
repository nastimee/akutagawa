from abc import ABC, abstractmethod


class Behavior(ABC):  # общий класс поведения
    @abstractmethod
    def do(self, name):
        pass


class MeowStrategy(Behavior):
    def do(self, name):
        print(f"{name} мяукает: мяу!")


class BarkStrategy(Behavior):
    def do(self, name):
        print(f"{name} лает: гав!")


class FlyStrategy(Behavior):
    def do(self, name):
        print(f"{name} взлетает")


class Animal:  # базовый класс животного
    def __init__(self, name, behavior):
        self.name = name
        self.behavior = behavior

    def set_behavior(self, behavior):
        self.behavior = behavior

    def act(self):
        self.behavior.do(self.name)


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, MeowStrategy())


class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, BarkStrategy())


cat = Cat("Барсик")
dog = Dog("Шарик")
cat.act()
dog.act()

# меняем поведение: собака "летит"
dog.set_behavior(FlyStrategy())
dog.act()
