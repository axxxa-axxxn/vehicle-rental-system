# main.py

from services.rental_service import RentalService
from data.sample_data import load_sample_data


def menu():
    print("\n" + "=" * 50)
    print("       VEHICLE RENTAL SYSTEM")
    print("=" * 50)
    print("1. Show Available Vehicles")
    print("2. Show All Vehicles")
    print("3. Show Customers")
    print("4. Rent Vehicle")
    print("5. Return Vehicle")
    print("6. Show Rental History")
    print("7. Exit")


def main():

    # Create Rental Service
    service = RentalService()

    # Load sample vehicles and customers
    load_sample_data(service)

    while True:

        menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            service.show_available_vehicles()

        elif choice == "2":
            service.show_all_vehicles()

        elif choice == "3":
            service.show_customers()

        elif choice == "4":

            try:
                customer_id = int(input("Enter Customer ID: "))
                vehicle_id = int(input("Enter Vehicle ID: "))
                days = int(input("Enter Number of Days: "))

                service.rent_vehicle(
                    customer_id,
                    vehicle_id,
                    days
                )

            except ValueError:
                print("\nInvalid input! Please enter numbers only.")

        elif choice == "5":

            try:
                vehicle_id = int(input("Enter Vehicle ID: "))
                service.return_vehicle(vehicle_id)

            except ValueError:
                print("\nInvalid Vehicle ID.")

        elif choice == "6":
            service.show_rentals()

        elif choice == "7":
            print("\nThank you for using Vehicle Rental System.")
            break

        else:
            print("\nInvalid Choice! Please try again.")


if __name__ == "__main__":
    main()