
class Room:

    def __init__(self, room_id, room_type, price_per_night, capacity):

        self.room_id = room_id
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.capacity = capacity

    def display_details(self):

        print("Room ID:", self.room_id)
        print("Room Type:", self.room_type)
        print("Price Per Night: ₹", self.price_per_night)
        print("Capacity:", self.capacity)
