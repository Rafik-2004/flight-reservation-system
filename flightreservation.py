class Passenger:
    users = []
    user_flight = []
    flight = [
        {
            'flight_no': 1001,
            'flight_name': 'airindia',
            'start_place': 'chennai',
            'end_place': 'delhi',
            'departure_time': 9.00,
            'Arrival_time': 11.00
        },
        {
            'flight_no': 1002,
            'flight_name': 'airindia',
            'start_place': 'chennai',
            'end_place': 'banglore',
            'departure_time': 10.00,
            'Arrival_time': 12.00
        },
        {
            'flight_no': 1003,
            'flight_name': 'airindia',
            'start_place': 'chennai',
            'end_place': 'trichy',
            'departure_time': 12.00,
            'Arrival_time': 13.00
        },
        {
            'flight_no': 1003,
            'flight_name': 'airindia',
            'start_place': 'trichy',
            'end_place': 'chennai',
            'departure_time': 12.00,
            'Arrival_time': 13.00
        }
    ]

    def __init__(self):
        self.username = ''
        self.password = ''

    def signup(self):
        a = input('Username: ').strip()
        b = input('Password: ').strip()

        if not a or not b:
            print("Username and password cannot be empty.")
            return

        for user in Passenger.users:
            if user['username'] == a:
                print('Username already exists.')
                return
        new_user = {'username': a, 'password': b}
        Passenger.users.append(new_user)
        print("Signup successful!")

    def signin(self):
        a = input('Enter your username: ').strip()
        b = input('Enter your password: ').strip()

        if not a or not b:
            print("Username and password cannot be empty.")
            return

        for user in Passenger.users:
            if user['username'] == a and user['password'] == b:
                self.username = a
                print("Signin successful!\n")
                while True:
                    print('\na. Check Availability\nb. Book Ticket\nc. Cancel Ticket\nd. Status Checking\ne. Exit')
                    f = input('Choose option: ').lower().strip()
                    if f == 'a':
                        print("\nAvailable Flights:")
                        for flight in Passenger.flight:
                            print(flight)
                    elif f == 'b':
                        start = input('Enter start place: ').lower().strip()
                        end = input('Enter end place: ').lower().strip()

                        if not start or not end:
                            print("Start place and end place cannot be empty.")
                            continue

                        found = False
                        for flight in Passenger.flight:
                            if flight['start_place'] == start and flight['end_place'] == end:
                                booking = {
                                    'username': self.username,
                                    'flight_no': flight['flight_no'],
                                    'flight_name': flight['flight_name'],
                                    'start_place': flight['start_place'],
                                    'end_place': flight['end_place'],
                                    'status': 'pending'
                                }
                                Passenger.user_flight.append(booking)
                                print('Booking successful')
                                found = True
                                break
                        if not found:
                            print('No matching flights available.')
                    elif f == 'c':
                        cancelled = False
                        updated_list = []
                        for booking in Passenger.user_flight:
                            if booking['username'] == self.username:
                                print("Cancelled ticket:", booking)
                                cancelled = True
                            else:
                                updated_list.append(booking)
                        Passenger.user_flight = updated_list
                        if cancelled:
                            print("Ticket(s) cancelled successfully.")
                        else:
                            print("No ticket found to cancel.")
                    elif f == 'd':
                        has_booking = False
                        for booking in Passenger.user_flight:
                            if booking['username'] == self.username:
                                print(booking)
                                has_booking = True
                        if not has_booking:
                            print("No bookings found.")
                    elif f == 'e':
                        print('Thank you for using the system.')
                        break
                    else:
                        print("Invalid option. Please try again.")
                return
        print("Invalid username or password. Please try again.")


class Cashier:
    def login(self):
        while True:
            print('\n1. Approve Ticket\n2. Cancel Ticket\n3. Exit')
            ch = input('Enter your choice: ').strip()

            if not ch.isdigit():   
                print("Enter a valid number.")
                continue

            if ch == '1':
                updated = False
                for booking in Passenger.user_flight:
                    if booking['status'] == 'pending':
                        booking['status'] = 'approved'
                        print("Ticket approved:", booking)
                        updated = True
                if not updated:
                    print("No pending tickets found.")
            elif ch == '2':
                username = input("Enter username to cancel ticket for: ").strip()

                if not username:
                    print("Username cannot be empty.")
                    continue

                removed = False
                updated_list = []
                for booking in Passenger.user_flight:
                    if booking['username'] == username:
                        print("Cancelling ticket:", booking)
                        removed = True
                    else:
                        updated_list.append(booking)
                Passenger.user_flight = updated_list
                if removed:
                    print("Ticket cancelled successfully.")
                else:
                    print("No tickets found for the username.")
            elif ch == '3':
                print('Thank you, cashier logged out.')
                break
            else:
                print("Invalid choice. Try again.")


print("Flight Reservation System")
p = Passenger()
c = Cashier()

while True:
    n = input('\n1. Passenger\n2. Cashier\n3. Exit\nChoose user type: ').strip()

    if not n.isdigit():   
        print("Enter a valid number.")
        continue

    n = int(n)
    if n == 1:
        m = input('1. Signup\n2. Signin\nChoose option: ').strip()
        if not m.isdigit():   
            print("Enter a valid number.")
            continue
        m = int(m)
        if m == 1:
            p.signup()
        elif m == 2:
            p.signin()
        else:
            print("Invalid option.")
    elif n == 2:
        c.login()
    elif n == 3:
        print("System Exit. Goodbye!")
        break
    else:
        print("Invalid choice.")
