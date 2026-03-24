class Room:
    def __init__(self, room_no, room_type):
        self.room_no = room_no
        self.room_type = room_type
        self.is_booked = False

    def show_info(self):
        status = "Booked" if self.is_booked else "Available"
        print(f"Room: {self.room_no}, Type: {self.room_type}, Status: {status}")


class Hotel:
    def __init__(self):
        self.rooms = [
            Room(101, "Single"),
            Room(102, "Single"),
            Room(201, "Double"),
            Room(202, "Double"),
            Room(301, "Suite")
        ]

    def show_available_rooms(self):
        print("\n--- Available Rooms ---")
        # available = False
        for r in self.rooms:
            if not r.is_booked:
                r.show_info()
                available = True
        if not available:
            print("No rooms available currently!")
        print()

    def book_room(self):
        room_no = input("Enter Room Number to Book: ")
        for r in self.rooms:
            if str(r.room_no) == room_no:
                if r.is_booked:
                    print("Room already booked!\n")
                else:
                    r.is_booked = True
                    print("Room booked successfully!\n")
                return
        print("Invalid Room Number!\n")

    def show_booked_rooms(self):
        print("\n--- Booked Rooms ---")
        booked = False
        for r in self.rooms:
            if r.is_booked:
                r.show_info()
                booked = True
        if not booked:
            print("No booked rooms!")
        print()


def main():
    hotel = Hotel()

    while True:
        print("===== Hotel Booking System =====")
        print("1. View Available Rooms")
        print("2. Book Room")
        print("3. View Booked Rooms")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            hotel.show_available_rooms()
        elif choice == "2":
            hotel.book_room()
        elif choice == "3":
           hotel.show_booked_rooms()
        elif choice == "4":
            print("Thank you! Visit Again 😄")
            break
        else:
            print("Invalid option!\n")


if __name__ == "__main__":
                main()




