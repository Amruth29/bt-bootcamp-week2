class Customer:
    def __init__(self, name):
        self.name = name


class Ship:
    def __init__(self, ship_id):
        self.ship_id = ship_id
        self.bookings = []

    def add_booking(self, amount):
        self.bookings.append(amount)

    def total_amount(self):
        return sum(self.bookings)


class CruiseShip(Ship):
    def __init__(self, ship_id):
        super().__init__(ship_id)
        self.customers = []

    def add_customer(self, customer):
        self.customers.append(customer)


class MarineCompany:
    def __init__(self):
        self.ships = []

    def add_ship(self, ship):
        self.ships.append(ship)

    def total_revenue(self):
        return sum(ship.total_amount() for ship in self.ships)


# Sample usage
cruise = CruiseShip("CR-01")
cruise.add_booking(5000)
cruise.add_customer(Customer("Ravi"))

cargo = Ship("CG-01")
cargo.add_booking(8000)

company = MarineCompany()
company.add_ship(cruise)
company.add_ship(cargo)

print("Total Company Revenue:", company.total_revenue())
print("Cruise Ship Revenue:", cruise.total_amount())
print("Cruise Customers:", [c.name for c in cruise.customers])
