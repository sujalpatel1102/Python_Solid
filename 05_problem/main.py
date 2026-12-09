from datetime import date

from models.customer import Customer
from models.room import Room
from models.booking import Booking
from services.room_inventory import Room_Inventory


# ---------------------------------
# 1. Create customers
# ---------------------------------

customer1 = Customer(
    101, "Sujal", "sujal@gmail.com",
    "9876543210", "Premium"
)

customer2 = Customer(
    102, "Rahul", "rahul@gmail.com",
    "9876543211", "Regular"
)


# ---------------------------------
# 2. Create rooms
# ---------------------------------

room1 = Room(201, "Standard", 2000, 2)
room2 = Room(202, "Deluxe", 3500, 2)
room3 = Room(203, "Suite", 6000, 4)
room4 = Room(204, "Presidential", 10000, 5)
room5 = Room(205, "Standard", 2000, 2)


# ---------------------------------
# 3. Create room inventory
# ---------------------------------

inventory = Room_Inventory()

inventory.add_room(room1)
inventory.add_room(room2)
inventory.add_room(room3)
inventory.add_room(room4)
inventory.add_room(room5)


# ---------------------------------
# 4. Create booking dates
# ---------------------------------

check_in_1 = date(2026, 12, 10)
check_out_1 = date(2026, 12, 13)

check_in_2 = date(2026, 12, 12)
check_out_2 = date(2026, 12, 15)

check_in_3 = date(2026, 12, 13)
check_out_3 = date(2026, 12, 16)


# ---------------------------------
# 5. First booking
# ---------------------------------

booking1 = Booking(
    501,
    customer1,
    room1,
    check_in_1,
    check_out_1
)

inventory.add_booking(booking1)


# ---------------------------------
# 6. Second booking - overlapping
# ---------------------------------

booking2 = Booking(
    502,
    customer2,
    room1,
    check_in_2,
    check_out_2
)

inventory.add_booking(booking2)


# ---------------------------------
# 7. Third booking - no overlap
# ---------------------------------

booking3 = Booking(
    503,
    customer2,
    room1,
    check_in_3,
    check_out_3
)

inventory.add_booking(booking3)



print("\n========== ALL BOOKINGS ==========")

inventory.display_bookings()


print("\n========== ROOM AVAILABILITY ==========")

available = inventory.is_available(
    201,
    date(2026, 12, 16),
    date(2026, 12, 18)
)

print("Room 201 Available:", available)
