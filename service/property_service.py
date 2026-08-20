from model.property import Property


class PropertyService:

    def __init__(self, property_dao):
        self.property_dao = property_dao

    def add_property(
        self,
        property_id,
        owner_name,
        location,
        price,
        property_type,
        status
    ):
        # Check whether the ID already exists
        existing_property = self.property_dao.find_property_by_id(property_id)

        if existing_property:
            return False

        property_data = Property(
            property_id,
            owner_name,
            location,
            price,
            property_type,
            status
        )

        self.property_dao.add_property(property_data)

        return True

    def get_all_properties(self):
        return self.property_dao.get_all_properties()

    def search_property(self, property_id):
        return self.property_dao.find_property_by_id(property_id)

    def update_property(
        self,
        property_id,
        owner_name,
        location,
        price,
        property_type,
        status
    ):
        property_data = Property(
            property_id,
            owner_name,
            location,
            price,
            property_type,
            status
        )

        return self.property_dao.update_property(property_data)

    def delete_property(self, property_id):
        return self.property_dao.delete_property(property_id)