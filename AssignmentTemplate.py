import copy


# Classes

class DeliveryAddress:
    def __init__(self, city: str, street: str, building_number: int):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self) -> str:
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: DeliveryAddress,
    ):
        self._tracking_code = tracking_code
        self.Description = description
        self.Weight = weight
        self._delivery_fee = 0.0
        self.UpdateDeliveryFee(delivery_fee)
        self.Destination = destination

    @property
    def TrackingCode(self) -> str:
        return self._tracking_code

    @property
    def Description(self) -> str:
        return self._description

    @Description.setter
    def Description(self, value: str):
        if not value or not value.strip():
            raise ValueError("Description cannot be empty.")
        self._description = value.strip()

    @property
    def Weight(self) -> float:
        return self._weight

    @Weight.setter
    def Weight(self, value: float):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = float(value)

    @property
    def DeliveryFee(self) -> float:
        return self._delivery_fee

    @property
    def Destination(self) -> DeliveryAddress:
        return self._destination

    @Destination.setter
    def Destination(self, value: DeliveryAddress):
        if not isinstance(value, DeliveryAddress):
            raise TypeError("Destination must be a DeliveryAddress instance.")
        self._destination = value

    @property
    def EstimatedCost(self) -> float:
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee: float):
        if new_fee > 0:
            self._delivery_fee = float(new_fee)

    def PrintShipment(self):
        print("-" * 40)
        print(f"Tracking Code : {self.TrackingCode}")
        print(f"Description   : {self.Description}")
        print(f"Weight        : {self.Weight}")
        print(f"Delivery Fee  : {self.DeliveryFee}")
        print(f"Destination   : {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost: {self.EstimatedCost}")
        print("-" * 40)


class DeliveryCenter:
    def __init__(self, capacity: int = 10):
        self._capacity = capacity
        self._shipments: list[Shipment | None] = [None] * capacity

    def indexer(self, index: int) -> Shipment | None:
        if 0 <= index < self._capacity:
            return self._shipments[index]
        return None

    def set_indexer(self, index: int, shipment: Shipment | None):
        if 0 <= index < self._capacity:
            self._shipments[index] = shipment

    def AddShipment(self, shipment: Shipment) -> bool:
        for i in range(self._capacity):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False

    def FindByTrackingCode(self, tracking_code: str) -> Shipment | None:
        for item in self._shipments:
            if item is not None and item.TrackingCode == tracking_code:
                return item
        return None


# main
def demonstrate_address_copy():
    print("\n=== DeliveryAddress Copy Demonstration ===")
    addr1 = DeliveryAddress("Cairo", "Tahrir St", 15)
    addr2 = copy.copy(addr1)
    addr2.City = "Alexandria"
    addr2.BuildingNumber = 42

    print("Original Address (addr1):", addr1.GetFullAddress())
    print("Copied Address   (addr2):", addr2.GetFullAddress())


def main():
    center = DeliveryCenter()

    for i in range(3):
        print(f"\nEnter details for Shipment #{i + 1}:")
        tracking_code = input("Tracking Code: ").strip()
        description = input("Description: ").strip()
        weight = float(input("Weight: "))
        delivery_fee = float(input("Delivery Fee: "))
        city = input("City: ").strip()
        street = input("Street: ").strip()
        building_number = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(
            tracking_code=tracking_code,
            description=description,
            weight=weight,
            delivery_fee=delivery_fee,
            destination=address,
        )

        if center.AddShipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")

    print("\n=== Stored Shipments ===")
    for i in range(3):
        shipment = center.indexer(i)
        if shipment is not None:
            shipment.PrintShipment()

    search_code = input("\nEnter a tracking code to search: ").strip()
    found = center.FindByTrackingCode(search_code)
    if found is not None:
        found.PrintShipment()
    else:
        print("Shipment not found.")

    demonstrate_address_copy()


if __name__ == "__main__":
    main()
