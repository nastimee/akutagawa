from abc import ABC, abstractmethod


class TravelStrategy(ABC):  # общий класс для всех видов транспорта
    @abstractmethod
    def travel(self, transportName, destination):
        pass


class BusTravel(TravelStrategy):
    def travel(self, transportName, destination):
        print(f"Еду на автобусе: {transportName} до {destination}")


class AirplaneTravel(TravelStrategy):
    def travel(self, transportName, destination):
        print(f"Лечу на самолете: {transportName} до {destination}")


class TrainTravel(TravelStrategy):  # свой транспорт
    def travel(self, transportName, destination):
        print(f"Еду на поезде: {transportName} до {destination}")


class ShipTravel(TravelStrategy):  # свой транспорт
    def travel(self, transportName, destination):
        print(f"Плыву на корабле: {transportName} до {destination}")


class TravelAgency:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def plan_trip(self, transportName, destination):
        self.strategy.travel(transportName, destination)


agency = TravelAgency(BusTravel())
agency.plan_trip("Двухэтажный", "Москва")

agency.set_strategy(TrainTravel())
agency.plan_trip("Сапсан", "Санкт-Петербург")

agency.set_strategy(AirplaneTravel())
agency.plan_trip("Sukhoi Superjet", "Токио")

agency.set_strategy(ShipTravel())
agency.plan_trip("Паром", "Осака")
