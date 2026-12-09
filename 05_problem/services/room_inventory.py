class Room_Inventory:

    def __init__(self):
        self.rooms = []
        self.bookings = []

    def add_room(self, room):
        for existing_room in self.rooms:
            if existing_room.room_id == room.room_id:
                raise ValueError(f"Room with ID {room.room_id} already exists.")
        self.rooms.append(room)
        print(f"Room {room.room_id} added successfully.")


    def get_room(self, room_id):
        for room in self.rooms:
            if room.room_id == room_id:
                return room
        return None

    def is_available(self, room_id, check_in, check_out):
        if check_in >= check_out:
            raise ValueError("Check-in date must be before check-out date.")

        room = self.get_room(room_id)

        if room is None:
            return False

        for booking in self.bookings:
            if booking.room.room_id == room_id and booking.status == "CONFIRMED":
                if (check_in < booking.check_out and check_out > booking.check_in):
                    return False
        return True

    def add_booking(self, booking):
        room = self.get_room(booking.room.room_id)

        if room is None:
            raise ValueError(f"Room with ID {booking.room.room_id} does not exist.")
        if booking.check_in >= booking.check_out:
            raise ValueError("Check-in date must be before check-out date.")

        if not self.is_available(booking.room.room_id, booking.check_in, booking.check_out):
            print(f"Room {booking.room.room_id} is not available for the selected dates.")
            return False

        self.bookings.append(booking)
        print(f"Booking added for room {booking.room.room_id} successfully.")
        return True

    def display_rooms(self):
        if not self.rooms:
            print("No rooms available.")
            return

        for room in self.rooms:
            room.display_details()

    def display_bookings(self):
        for booking in self.bookings:
            booking.display_booking()

                


