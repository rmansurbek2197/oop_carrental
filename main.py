class Car:
    def __init__(self, cid, model):
        self.cid = cid
        self.model = model
        self.available = True


class User:
    def __init__(self, uid, name):
        self.uid = uid
        self.name = name
        self.rented = []


class RentalSystem:
    def __init__(self):
        self.cars = {}
        self.users = {}

    def add_car(self, car):
        self.cars[car.cid] = car

    def add_user(self, user):
        self.users[user.uid] = user

    def rent(self, uid, cid):
        if uid in self.users and cid in self.cars:
            car = self.cars[cid]
            if car.available:
                car.available = False
                self.users[uid].rented.append(cid)
