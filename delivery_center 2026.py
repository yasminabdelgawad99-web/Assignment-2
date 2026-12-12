class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return str(self.building_number) + " " + self.street + " St, " + self.city

    def __str__(self):
        return self.get_full_address()


class Shipment:

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = description
        self.__weight = weight
        self.__delivery_fee = delivery_fee
        self.__destination = destination

        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
        self.set_destination(destination)

    def get_tracking_code(self):
        return self.__tracking_code

    def get_description(self):
        return self.__description

    def set_description(self, description):
        if description.strip() == "":
            print("Description cannot be empty.")
        else:
            self.__description = description

    def get_weight(self):
        return self.__weight

    def set_weight(self, weight):
        if weight <= 0:
            print("Weight must be greater than 0.")
        else:
            self.__weight = weight

    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, fee):
        if fee <= 0:
            print("Delivery fee must be greater than 0.")
        else:
            self.__delivery_fee = fee

    def get_destination(self):
        return self.__destination

    def set_destination(self, destination):
        if destination is None:
            print("Destination cannot be empty.")
        else:
            self.__destination = destination

    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def print_details(self):
        print("Tracking Code :", self.get_tracking_code())
        print("Description   :", self.get_description())
        print("Weight        :", self.get_weight(), "KG")
        print("Delivery Fee  :", self.get_delivery_fee(), "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")

    def print_shipment(self):
        print(self.type_name)
        print()
        self.print_details()


class StandardShipment(Shipment):
    type_name = "Standard Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)


class ExpressShipment(Shipment):
    type_name = "Express Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__extra_fee = 0
        self.set_extra_fee(extra_fee)

    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, extra_fee):
        if extra_fee < 0:
            print("Extra fee must be greater than or equal to 0.")
        else:
            self.__extra_fee = extra_fee

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__extra_fee

    def print_details(self):
        print("Tracking Code :", self.get_tracking_code())
        print("Description   :", self.get_description())
        print("Weight        :", self.get_weight(), "KG")
        print("Delivery Fee  :", self.get_delivery_fee(), "EGP")
        print("Extra Fee     :", self.get_extra_fee(), "EGP")
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")


class InternationalShipment(Shipment):
    type_name = "International Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__destination_country = ""
        self.__customs_fee = 0
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    def get_destination_country(self):
        return self.__destination_country

    def set_destination_country(self, country):
        if country.strip() == "":
            print("Destination country cannot be empty.")
        else:
            self.__destination_country = country

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, customs_fee):
        if customs_fee < 0:
            print("Customs fee must be greater than or equal to 0.")
        else:
            self.__customs_fee = customs_fee

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__customs_fee

    def print_details(self):
        print("Tracking Code       :", self.get_tracking_code())
        print("Description         :", self.get_description())
        print("Weight              :", self.get_weight(), "KG")
        print("Delivery Fee        :", self.get_delivery_fee(), "EGP")
        print("Destination Country :", self.get_destination_country())
        print("Customs Fee         :", self.get_customs_fee(), "EGP")
        print("Estimated Cost      :", self.get_estimated_cost(), "EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20      # private list, up to 20 shipments

    def indexer(self, index, shipment=None):
        if index < 0 or index >= len(self.__shipments):
            if shipment is None:
                return None
            return
        if shipment is None:
            return self.__shipments[index]
        self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_shipment(self, tracking_code):
        for s in self.__shipments:
            if s is not None and s.get_tracking_code() == tracking_code:
                return s
        return None

    def remove_shipment(self, tracking_code):
        for i in range(len(self.__shipments)):
            s = self.__shipments[i]
            if s is not None and s.get_tracking_code() == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("=" * 42)
        print("Delivery Center :", self.center_name)
        print("=" * 42)
        count = 0
        for s in self.__shipments:
            if s is not None:
                s.print_shipment()
                print()
                print("-" * 42)
                print()
                count = count + 1
        if count == 0:
            print("No shipments in this center.")


def read_text(message):
    while True:
        value = input(message)
        if value.strip() != "":
            return value
        print("Value cannot be empty, try again.")


def to_number(text):
    text = text.lower().replace("egp", "").replace("kg", "").strip()
    if text.replace(".", "", 1).isdigit():
        if "." in text:
            return float(text)
        return int(text)
    return None


def read_float(message, allow_zero=False):
    while True:
        value = to_number(input(message))
        if value is not None and (value > 0 or (allow_zero and value == 0)):
            return value
        print("Invalid value, try again.")


def read_int(message):
    while True:
        value = to_number(input(message))
        if value is not None and value > 0:
            return int(value)
        print("Invalid value, try again.")


def read_common_data(title):
    print("\n---", title, "---")
    code = read_text("Tracking Code: ")
    description = read_text("Description: ")
    weight = read_float("Weight (KG): ")
    fee = read_float("Delivery Fee: ")
    city = read_text("City: ")
    street = read_text("Street: ")
    building = read_int("Building Number: ")
    address = DeliveryAddress(city, street, building)
    return code, description, weight, fee, address


def add_to_center(center, shipment):
    if center.add_shipment(shipment):
        print("Shipment Added Successfully.")
    else:
        print("Delivery center is full.")


def main():
    name = read_text("Enter Delivery Center Name:\n")
    center = DeliveryCenter(name)

    # Standard shipment
    code, desc, weight, fee, addr = read_common_data("Standard Shipment")
    standard = StandardShipment(code, desc, weight, fee, addr)

    # Express shipment
    code, desc, weight, fee, addr = read_common_data("Express Shipment")
    extra = read_float("Extra Fee: ", True)
    express = ExpressShipment(code, desc, weight, fee, addr, extra)

    # International shipment
    code, desc, weight, fee, addr = read_common_data("International Shipment")
    country = read_text("Destination Country: ")
    customs = read_float("Customs Fee: ", True)
    international = InternationalShipment(code, desc, weight, fee, addr, country, customs)

    print()
    add_to_center(center, standard)
    add_to_center(center, express)
    add_to_center(center, international)

    print()
    center.print_all_shipments()

    # search
    code = input("\nEnter a tracking code to search: ")
    found = center.find_shipment(code)
    if found is not None:
        print()
        found.print_shipment()
    else:
        print("Shipment not found.")

    # remove
    code = input("\nEnter a tracking code to remove: ")
    if center.remove_shipment(code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")

    print("\nRemaining shipments:\n")
    center.print_all_shipments()


main()
