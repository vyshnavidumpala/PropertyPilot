from dao.property_dao import PropertyDAO
from service.property_service import PropertyService
from util.input_util import InputUtil


def add_property(service):
    print("\n========== ADD PROPERTY ==========")

    property_id = InputUtil.get_non_empty_input("Enter Property ID: ")
    owner_name = InputUtil.get_non_empty_input("Enter Owner Name: ")
    location = InputUtil.get_non_empty_input("Enter Location: ")
    price = InputUtil.get_positive_number("Enter Price: ")
    property_type = InputUtil.get_non_empty_input("Enter Property Type: ")
    status = InputUtil.get_non_empty_input("Enter Status: ")

    added = service.add_property(
        property_id,
        owner_name,
        location,
        price,
        property_type,
        status
    )

    if added:
        print("\nProperty added successfully!")
    else:
        print("\nProperty ID already exists!")


def view_properties(service):
    print("\n========== ALL PROPERTIES ==========")

    properties = service.get_all_properties()

    if not properties:
        print("No properties available.")
        return

    for property_data in properties:
        property_data.display_property()


def search_property(service):
    print("\n========== SEARCH PROPERTY ==========")

    property_id = InputUtil.get_non_empty_input(
        "Enter Property ID: "
    )

    property_data = service.search_property(property_id)

    if property_data:
        print("\nProperty found!")
        property_data.display_property()
    else:
        print("\nProperty not found.")


def update_property(service):
    print("\n========== UPDATE PROPERTY ==========")

    property_id = InputUtil.get_non_empty_input(
        "Enter Property ID: "
    )

    existing_property = service.search_property(property_id)

    if not existing_property:
        print("\nProperty not found.")
        return

    print("\nEnter new details:")

    owner_name = InputUtil.get_non_empty_input(
        "Enter Owner Name: "
    )

    location = InputUtil.get_non_empty_input(
        "Enter Location: "
    )

    price = InputUtil.get_positive_number(
        "Enter Price: "
    )

    property_type = InputUtil.get_non_empty_input(
        "Enter Property Type: "
    )

    status = InputUtil.get_non_empty_input(
        "Enter Status: "
    )

    updated = service.update_property(
        property_id,
        owner_name,
        location,
        price,
        property_type,
        status
    )

    if updated:
        print("\nProperty updated successfully!")
    else:
        print("\nUnable to update property.")


def delete_property(service):
    print("\n========== DELETE PROPERTY ==========")

    property_id = InputUtil.get_non_empty_input(
        "Enter Property ID: "
    )

    property_data = service.search_property(property_id)

    if not property_data:
        print("\nProperty not found.")
        return

    print("\nProperty to be deleted:")
    property_data.display_property()

    confirmation = input(
        "\nAre you sure you want to delete this property? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        deleted = service.delete_property(property_id)

        if deleted:
            print("\nProperty deleted successfully!")
        else:
            print("\nUnable to delete property.")
    else:
        print("\nDelete operation cancelled.")


def main():

    # Create DAO
    property_dao = PropertyDAO()

    # Create Service
    property_service = PropertyService(property_dao)

    while True:

        print("\n========================================")
        print("             PROPERTY PILOT")
        print("       Property Management System")
        print("========================================")

        print("1. Add Property")
        print("2. View Properties")
        print("3. Search Property")
        print("4. Update Property")
        print("5. Delete Property")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            add_property(property_service)

        elif choice == "2":

            view_properties(property_service)

        elif choice == "3":

            search_property(property_service)

        elif choice == "4":

            update_property(property_service)

        elif choice == "5":

            delete_property(property_service)

        elif choice == "6":

            print("\n========================================")
            print(" Thank you for using PropertyPilot!")
            print("========================================")
            break

        else:

            print("\nInvalid choice!")
            print("Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()