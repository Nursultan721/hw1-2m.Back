class Car:
    def __init__(self, brand, year, color):
        self.brand = brand
        self.year = year
        self.color = color

    def show_info(self):
        print(f"Марка: {self.brand}")
        print(f"Год: {self.year}")
        print(f"Цвет: {self.color}")
        print()


car1 = Car("Toyota", 2020, "Белый")
car2 = Car("BMW", 2022, "Черный")
car3 = Car("Honda", 2019, "Синий")

car1.show_info()
car2.show_info()
car3.show_info()





class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.battery = battery

    def charge(self):
        self.battery = 100
        print(f"Телефон заряжен. Заряд: {self.battery}%")

    def use(self):
        self.battery -= 10
        if self.battery < 0:
            self.battery = 0
        print("Телефон используется")
        print(f"Заряд: {self.battery}%")

phone = Phone("iPhone 15", 80)
phone.use()    
phone.charge() 