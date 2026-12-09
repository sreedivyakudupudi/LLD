from airtraffic_controller import AirTrafficController
from airplane import AirPlane
def main():

    atc = AirTrafficController()

    flight1 = AirPlane("Indigo-101", atc)
    flight2 = AirPlane("AirIndia-202", atc)
    flight3 = AirPlane("Indigo-303", atc)

    flight1.request_landing()

    flight2.request_takeoff()

    flight1.finish_task()

    flight2.request_takeoff()

    flight3.request_landing()


if __name__ == "__main__":
    main()