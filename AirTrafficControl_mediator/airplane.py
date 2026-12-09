class AirPlane:
    def __init__(self, name, mediator):
        self.name = name
        self.mediator = mediator

    def request_landing(self):
        self.mediator.request_landing(self)

    def request_takeoff(self):
        self.mediator.request_takeoff(self)

    def finish_task(self):
        self.mediator.release_runway(self)

    def receive_permission(self, message):
        print(f"{self.name}: {message}")