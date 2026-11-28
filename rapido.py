from collections import defaultdict

class User:
    def __init__(self, name, gender=None, age=None):
        self.name = name
        self.gender = gender
        self.age = age
        self.vehicles = []
        self.rides_taken = 0
        self.rides_offered = 0

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)


class Vehicle:
    def __init__(self, vehicle_type, registration_number):
        self.vehicle_type = vehicle_type
        self.registration_number = registration_number
        self.active_ride = None


class Ride:
    def __init__(self, driver, vehicle, origin, destination, seats):
        self.driver = driver
        self.vehicle = vehicle
        self.origin = origin
        self.destination = destination
        self.available_seats = seats
        self.is_active = True
        self.passengers = []

    def take_ride(self, passenger, seats):
        if seats <= self.available_seats:
            self.passengers.append(passenger)
            self.available_seats -= seats
            return True
        return False


class RideSharingService:
    def __init__(self):
        self.users = {}
        self.rides = []
        self.ride_history = []

    # User onboarding
    def add_user(self, user_detail):
        parts = user_detail.split(", ")
        name = parts[0]
        gender = parts[1] if len(parts) > 1 else None
        age = int(parts[2]) if len(parts) > 2 else None
        self.users[name] = User(name, gender, age)
        print(f"User {name} added.")

    # Add vehicle to user
    def add_vehicle(self, vehicle_detail):
        parts = vehicle_detail.split(", ")
        user_name = parts[0]
        vehicle_type = parts[1]
        registration_number = parts[2]
        if user_name not in self.users:
            print(f"User {user_name} does not exist!")
            return
        vehicle = Vehicle(vehicle_type, registration_number)
        self.users[user_name].add_vehicle(vehicle)
        print(f"Vehicle {vehicle_type}, {registration_number} added to {user_name}.")

    # Offer a ride
    def offer_ride(self, ride_detail):
        parts = ride_detail.split(", ")
        driver_name = parts[0]
        origin = parts[1].split("=")[1]
        seats = int(parts[2].split("=")[1])
        vehicle_type, reg_no = parts[3].split(" ")
        destination = parts[4].split("=")[1]

        driver = self.users.get(driver_name)
        vehicle = next((v for v in driver.vehicles if v.vehicle_type == vehicle_type and v.registration_number == reg_no), None)

        if vehicle is None:
            print(f"Vehicle not found for driver {driver_name}")
            return
        if vehicle.active_ride:
            print(f"Ride already active for vehicle {vehicle.vehicle_type} {vehicle.registration_number}.")
            return

        ride = Ride(driver, vehicle, origin, destination, seats)
        self.rides.append(ride)
        vehicle.active_ride = ride
        driver.rides_offered += 1
        print(f"Ride offered by {driver_name} from {origin} to {destination} with {seats} seats.")

    # Select ride
    def select_ride(self, selection_detail):
        parts = selection_detail.split(", ")
        passenger_name = parts[0]
        origin = parts[1].split("=")[1]
        destination = parts[2].split("=")[1]
        seats = int(parts[3].split("=")[1])

        # Handle strategy which may or may not have '='
        if "=" in parts[4]:
            strategy = parts[4].split("=")[1]
        else:
            strategy = parts[4]

        passenger = self.users.get(passenger_name)
        possible_rides = [ride for ride in self.rides if ride.is_active and ride.origin == origin and ride.destination == destination and ride.available_seats >= seats]

        if not possible_rides:
            print(f"No rides found for {passenger_name}")
            return None

        selected_ride = None
        if strategy == "Most Vacant":
            selected_ride = max(possible_rides, key=lambda r: r.available_seats)
        else:  # Preferred Vehicle
            selected_ride = next((r for r in possible_rides if r.vehicle.vehicle_type == strategy), None)
            if not selected_ride:
                print(f"No rides found for {passenger_name} with preferred vehicle {strategy}")
                return None

        if selected_ride.take_ride(passenger, seats):
            passenger.rides_taken += 1
            print(f"{passenger_name} successfully booked ride from {origin} to {destination} in {selected_ride.vehicle.vehicle_type}.")
            return selected_ride
        else:
            print(f"Not enough seats for {passenger_name}")
            return None

    # End ride
    def end_ride(self, ride):
        if ride and ride.is_active:
            ride.is_active = False
            ride.vehicle.active_ride = None
            self.ride_history.append(ride)
            print(f"Ride from {ride.origin} to {ride.destination} ended.")

    # Print stats
    def print_ride_stats(self):
        for user in self.users.values():
            print(f"{user.name}: {user.rides_taken} Taken, {user.rides_offered} Offered")


# Driver code to test
if __name__ == "__main__":
    service = RideSharingService()

    # Onboard users
    service.add_user("Rohan, M, 36")
    service.add_vehicle("Rohan, Swift, KA-01-12345")
    service.add_user("Shashank, M, 29")
    service.add_vehicle("Shashank, Baleno, TS-05-62395")
    service.add_user("Nandini, F, 29")
    service.add_user("Shipra, F, 27")
    service.add_vehicle("Shipra, Polo, KA-05-41491")
    service.add_vehicle("Shipra, Activa, KA-12-12332")
    service.add_user("Gaurav, M, 29")
    service.add_user("Rahul, M, 35")
    service.add_vehicle("Rahul, XUV, KA-05-1234")

    # Offer rides
    service.offer_ride("Rohan, Origin=Hyderabad, Available Seats=1, Swift KA-01-12345, Destination=Bangalore")
    service.offer_ride("Shipra, Origin=Bangalore, Available Seats=1, Activa KA-12-12332, Destination=Mysore")
    service.offer_ride("Shipra, Origin=Bangalore, Available Seats=2, Polo KA-05-41491, Destination=Mysore")
    service.offer_ride("Shashank, Origin=Hyderabad, Available Seats=2, Baleno TS-05-62395, Destination=Bangalore")
    service.offer_ride("Rahul, Origin=Hyderabad, Available Seats=5, XUV KA-05-1234, Destination=Bangalore")
    service.offer_ride("Rohan, Origin=Bangalore, Available Seats=1, Swift KA-01-12345, Destination=Pune")  # Should fail

    # Select rides
    r1 = service.select_ride("Nandini, Origin=Bangalore, Destination=Mysore, Seats=1, Most Vacant")
    r2 = service.select_ride("Gaurav, Origin=Bangalore, Destination=Mysore, Seats=1, Preferred Vehicle=Activa")
    r3 = service.select_ride("Shashank, Origin=Mumbai, Destination=Bangalore, Seats=1, Most Vacant")
    r4 = service.select_ride("Rohan, Origin=Hyderabad, Destination=Bangalore, Seats=1, Preferred Vehicle=Baleno")
    r5 = service.select_ride("Shashank, Origin=Hyderabad, Destination=Bangalore, Seats=1, Preferred Vehicle=Polo")

    # End rides
    service.end_ride(r1)
    service.end_ride(r2)
    service.end_ride(r3)
    service.end_ride(r4)

    # Print stats
    service.print_ride_stats()
