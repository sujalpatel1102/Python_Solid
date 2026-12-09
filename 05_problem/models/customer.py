class Customer:
    def __init__(self, customer_id, name, email, phone, membership_type):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.membership_type = membership_type

    def display_details(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")
        print(f"Membership Type: {self.membership_type}\n")
 