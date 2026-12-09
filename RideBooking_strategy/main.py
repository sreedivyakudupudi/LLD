from ride_booking import RideBooking
from auto_pricing import AutoPricing
from car_pricing import CarPricing
from bike_pricing import BikePricing


def main():
    bike_booking = RideBooking(BikePricing())
    auto_booking = RideBooking(AutoPricing())
    car_booking = RideBooking(CarPricing())

    print(f"Bike fare: ${bike_booking.calculate_fare(10)}")
    print(f"Auto fare: ${auto_booking.calculate_fare(10)}")
    print(f"Car fare: ${car_booking.calculate_fare(10)}")

if __name__ == "__main__":
    main()