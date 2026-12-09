from mediator import Mediator
class AirTrafficController(Mediator):
    def __init__(self):
        self.runway_occupied = False
        self.current_airplane = None

    def request_landing(self, plane):
        if(self.runway_occupied):
            plane.receive_permission("Runway not availble")
        else:
            plane.receive_permission(
                "Landing permission granted!"
            )
            self.runway_occupied = True
            self.current_airplane = plane

    def request_takeoff(self, plane):
        if(self.runway_occupied):
            plane.receive_permission("Runway not availble")
        else:
            msg = "Takeoff permission granted to "+ plane.name
            plane.receive_permission(msg)
            self.runway_occupied = True
            self.current_airplane = plane

    def release_runway(self, plane):
        self.runway_occupied = False
        self.current_airplane = None
        print("Runway Released")
