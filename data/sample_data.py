# data/sample_data.py

from models.car import Car
from models.bike import Bike
from models.customer import Customer


def load_sample_data(service):
    """Load sample vehicles and customers into the rental service."""

    # -------------------------
    # Cars
    # -------------------------

    service.add_vehicle(
        Car(
            vehicle_id=1,
            brand="Toyota",
            model="Corolla",
            rent_per_day=3000,
            fuel_type="Petrol",
            doors=4
        )
    )

    service.add_vehicle(
        Car(
            vehicle_id=2,
            brand="Honda",
            model="Civic",
            rent_per_day=4500,
            fuel_type="Petrol",
            doors=4
        )
    )

    service.add_vehicle(
        Car(
            vehicle_id=3,
            brand="Suzuki",
            model="Alto",
            rent_per_day=2000,
            fuel_type="Petrol",
            doors=4
        )
    )

    # -------------------------
    # Bikes
    # -------------------------

    service.add_vehicle(
        Bike(
            vehicle_id=101,
            brand="Honda",
            model="CG125",
            rent_per_day=1200,
            engine_cc=125,
            bike_type="Standard"
        )
    )

    service.add_vehicle(
        Bike(
            vehicle_id=102,
            brand="Yamaha",
            model="YBR125",
            rent_per_day=1500,
            engine_cc=125,
            bike_type="Standard"
        )
    )

    service.add_vehicle(
        Bike(
            vehicle_id=103,
            brand="Suzuki",
            model="GS150",
            rent_per_day=1800,
            engine_cc=150,
            bike_type="Sports"
        )
    )

    # -------------------------
    # Customers
    # -------------------------

    service.add_customer(
        Customer(
            customer_id=1,
            name="Ali",
            phone="03001234567"
        )
    )

    service.add_customer(
        Customer(
            customer_id=2,
            name="Ahmed",
            phone="03111234567"
        )
    )

    service.add_customer(
        Customer(
            customer_id=3,
            name="Fatima",
            phone="03221234567"
        )
    )