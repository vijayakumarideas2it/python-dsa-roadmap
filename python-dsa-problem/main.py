class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary * 12

    def save_to_database(self):
        print("Saving employee to database")

    def generate_report(self):
        print("Generating employee report")

    def send_email(self):
        print("Sending employee email")
































class Payment:
    def pay(self, payment_type, amount):
        if payment_type == "credit_card":
            print(f"Paid {amount} using Credit Card")

        elif payment_type == "upi":
            print(f"Paid {amount} using UPI")

        elif payment_type == "paypal":
            print(f"Paid {amount} using PayPal")
































class Bird:
    def fly(self):
        print("Bird is flying")


class Sparrow(Bird):
    def fly(self):
        print("Sparrow is flying")


class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins cannot fly")

def make_bird_fly(bird):
    bird.fly()


sparrow = Sparrow()
penguin = Penguin()

make_bird_fly(sparrow)
make_bird_fly(penguin)


































from abc import ABC, abstractmethod


class Machine(ABC):

    @abstractmethod
    def print_document(self):
        pass

    @abstractmethod
    def scan_document(self):
        pass

    @abstractmethod
    def fax_document(self):
        pass


class SimplePrinter(Machine):

    def print_document(self):
        print("Printing document")

    def scan_document(self):
        raise NotImplementedError("Cannot scan")

    def fax_document(self):
        raise NotImplementedError("Cannot fax")

































class MySQLDatabase:

    def save(self, data):
        print(f"Saving {data} into MySQL")


class UserService:

    def __init__(self):
        self.database = MySQLDatabase()

    def create_user(self, user):
        self.database.save(user)

service = UserService()
service.create_user("John")