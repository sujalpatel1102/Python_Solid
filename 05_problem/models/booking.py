
class Booking:

    def __init__(self, booking_id, customer, room, check_in, check_out):

        self.booking_id = booking_id
        self.customer = customer
        self.room = room
        self.check_in = check_in
        self.check_out = check_out
        self.status = "CONFIRMED"

    def display_booking(self):

        print("Booking ID:", self.booking_id)
        print("Customer:", self.customer.name)
        print("Room ID:", self.room.room_id)
        print("Room Type:", self.room.room_type)
        print("Check-in:", self.check_in)
        print("Check-out:", self.check_out)
        print("Status:", self.status)
