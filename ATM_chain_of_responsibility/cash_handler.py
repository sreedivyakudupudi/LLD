class CashHandler():
    def __init__(self, denomination):
        self.denomination = denomination
        self.next = None

    def set_next(self, handler):
        self.next = handler
        return handler

    def dispense(self, request):
        if request.amount >= self.denomination:
            note_count = request.amount//self.denomination
            request.amount = request.amount % self.denomination
            print(f"Dispensing {note_count} x ${self.denomination}")
        self.forward(request)

    def forward(self, request):
        if self.next is not None:
            self.next.dispense(request)
        else:
            print("Remaining: $", request.amount)

