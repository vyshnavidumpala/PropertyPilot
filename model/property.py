class Property:

    def __init__(self, property_id, owner_name, location, price, property_type, status):
        self.property_id = property_id
        self.owner_name = owner_name
        self.location = location
        self.price = price
        self.property_type = property_type
        self.status = status

    def display_property(self):
        print("\n------------------------------")
        print("Property ID   :", self.property_id)
        print("Owner Name    :", self.owner_name)
        print("Location      :", self.location)
        print("Price         :", self.price)
        print("Property Type :", self.property_type)
        print("Status        :", self.status)
        print("------------------------------")