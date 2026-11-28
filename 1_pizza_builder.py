from enum import Enum


class Pizza:  # пицца
    def __init__(self):
        self.name = None
        self.dough = None
        self.sauces = []     # список соусов
        self.cheeses = []    # список сыров
        self.toppings = []   # список добавок

    def __str__(self):
        return f"Пицца {self.name}: тесто={self.dough}, соусы={self.sauces}, сыры={self.cheeses}, добавки={self.toppings}"


class Dough(Enum):
    THIN = "тонкое"
    THICK = "толстое"


class Sauce(Enum):
    TOMATO = "томатный"
    CREAM = "сливочный"
    PESTO = "песто"


class Cheese(Enum):
    MOZZARELLA = "моцарелла"
    PARMESAN = "пармезан"
    DOR_BLUE = "дор блю"
    CHEDDAR = "чеддер"


class Topping(Enum):
    MUSHROOMS = "грибы"
    HAM = "ветчина"
    OLIVES = "оливки"


class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def set_name(self, name):
        self.pizza.name = name
        return self

    def build_dough(self, dough):
        self.pizza.dough = dough.value
        return self

    def build_sauces(self, sauces):  # несколько соусов
        for s in sauces:
            self.pizza.sauces.append(s.value)
        return self

    def build_cheeses(self, cheeses):  # несколько сыров
        for c in cheeses:
            self.pizza.cheeses.append(c.value)
        return self

    def build_toppings(self, toppings):
        for t in toppings:
            self.pizza.toppings.append(t.value)
        return self

    def bake(self):
        return self.pizza


# Своя пицца
pizza = (PizzaBuilder()
         .set_name("Грибная")
         .build_dough(Dough.THICK)
         .build_sauces([Sauce.CREAM])
         .build_cheeses([Cheese.MOZZARELLA])
         .build_toppings([Topping.MUSHROOMS, Topping.HAM])
         .bake())
print(pizza)

# Дополнительное задание: пицца "4 сыра"
pizza2 = (PizzaBuilder()
          .set_name("4 сыра")
          .build_dough(Dough.THIN)
          .build_sauces([Sauce.CREAM, Sauce.PESTO])
          .build_cheeses([Cheese.MOZZARELLA, Cheese.PARMESAN, Cheese.DOR_BLUE, Cheese.CHEDDAR])
          .bake())
print(pizza2)
