class Employee:
    def __init__(self):
        self.emp_id = None
        self.name = None
        self.address = None

    def store_data(self, emp_id, name, address):
        self.emp_id = emp_id
        self.name = name
        self.address = address

    def show_data(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Street:", self.address.street)
        print("City:", self.address.city)
        print("Pincode:", self.address.pincode)
