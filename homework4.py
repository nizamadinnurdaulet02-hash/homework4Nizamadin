from abc import ABC, abstractmethod


 
class IVehicle(ABC):
    @abstractmethod
    def drive(self):
        pass

    @abstractmethod
    def refuel(self):
        pass



class Car(IVehicle):
    def __init__(self, brand: str, model: str, fuel_type: str):
        self.brand = brand
        self.model = model
        self.fuel_type = fuel_type

    def drive(self):
        print(f"🚗 {self.brand} {self.model} едет по дороге!")

    def refuel(self):
        print(f"⛽ Автомобиль {self.brand} заправляется {self.fuel_type}.")


class Motorcycle(IVehicle):
    def __init__(self, moto_type: str, engine_volume: int):
        self.moto_type = moto_type
        self.engine_volume = engine_volume

    def drive(self):
        print(f"🏍️ Мотоцикл ({self.moto_type}, {self.engine_volume}cc) мчится по трассе!")

    def refuel(self):
        print("⛽ Мотоцикл заправлен бензином.")


class Truck(IVehicle):
    def __init__(self, capacity_tons: float, axles: int):
        self.capacity_tons = capacity_tons
        self.axles = axles

    def drive(self):
        print(f"🚚 Грузовик с грузоподъемностью {self.capacity_tons} тонн едет по шоссе!")

    def refuel(self):
        print("⛽ Грузовик заправляется дизельным топливом.")



class Bus(IVehicle):
    def __init__(self, brand: str, seats: int):
        self.brand = brand
        self.seats = seats

    def drive(self):
        print(f"🚌 Автобус {self.brand} перевозит {self.seats} пассажиров!")

    def refuel(self):
        print("⛽ Автобус заправлен дизельным топливом.")



class Scooter(IVehicle):
    def __init__(self, battery_capacity: int):
        self.battery_capacity = battery_capacity

    def drive(self):
        print(f"🛴 Электросамокат едет со скоростью 25 км/ч!")

    def refuel(self):
        print(f"🔋 Зарядка батареи до {self.battery_capacity}% завершена!")



class VehicleFactory(ABC):
    @abstractmethod
    def create_vehicle(self) -> IVehicle:
        pass



class CarFactory(VehicleFactory):
    def __init__(self, brand: str, model: str, fuel_type: str):
        self.brand = brand
        self.model = model
        self.fuel_type = fuel_type

    def create_vehicle(self) -> IVehicle:
        return Car(self.brand, self.model, self.fuel_type)


class MotorcycleFactory(VehicleFactory):
    def __init__(self, moto_type: str, engine_volume: int):
        self.moto_type = moto_type
        self.engine_volume = engine_volume

    def create_vehicle(self) -> IVehicle:
        return Motorcycle(self.moto_type, self.engine_volume)


class TruckFactory(VehicleFactory):
    def __init__(self, capacity_tons: float, axles: int):
        self.capacity_tons = capacity_tons
        self.axles = axles

    def create_vehicle(self) -> IVehicle:
        return Truck(self.capacity_tons, self.axles)


class BusFactory(VehicleFactory):
    def __init__(self, brand: str, seats: int):
        self.brand = brand
        self.seats = seats

    def create_vehicle(self) -> IVehicle:
        return Bus(self.brand, self.seats)


class ScooterFactory(VehicleFactory):
    def __init__(self, battery_capacity: int):
        self.battery_capacity = battery_capacity

    def create_vehicle(self) -> IVehicle:
        return Scooter(self.battery_capacity)



def create_vehicle_from_user():
    print("\nВыберите тип транспорта:")
    print("1. Автомобиль")
    print("2. Мотоцикл")
    print("3. Грузовик")
    print("4. Автобус")
    print("5. Электросамокат")

    choice = input("Введите номер: ")

    if choice == "1":
        brand = input("Марка: ")
        model = input("Модель: ")
        fuel_type = input("Тип топлива (бензин/дизель/электро): ")
        factory = CarFactory(brand, model, fuel_type)
    elif choice == "2":
        moto_type = input("Тип мотоцикла (спортивный/туристический): ")
        engine_volume = int(input("Объем двигателя (cc): "))
        factory = MotorcycleFactory(moto_type, engine_volume)
    elif choice == "3":
        capacity = float(input("Грузоподъемность (тонн): "))
        axles = int(input("Количество осей: "))
        factory = TruckFactory(capacity, axles)
    elif choice == "4":
        brand = input("Марка автобуса: ")
        seats = int(input("Количество мест: "))
        factory = BusFactory(brand, seats)
    elif choice == "5":
        battery = int(input("Заряд батареи (%): "))
        factory = ScooterFactory(battery)
    else:
        print("❌ Неверный выбор.")
        return None

    return factory.create_vehicle()



if __name__ == "__main__":
    print("🚦 Система управления транспортом (Factory Method)\n")

    vehicle = create_vehicle_from_user()
    if vehicle:
        print("\n✅ Транспорт успешно создан!")
        vehicle.drive()
        vehicle.refuel()
