import pandas as pd

df = pd.read_csv("hotels.csv", dtype={"id":str})
df_card = pd.read_csv("cards.csv", dtype=str).to_dict("records")
df_card_security = pd.read_csv("card-security.csv", dtype=str)


class Hotel:
    def __init__(self, hotel_id):
        self.hotel_id = hotel_id
        self.name = df.loc[df["id"] == self.hotel_id, "name"].squeeze()

    def book(self):
        """change availabilty of the hotel to no"""
        df.loc[df["id"] == self.hotel_id, "available"] = "no"
        df.to_csv("hotels.csv", index=False)


    def available(self):
        """check if the hotel is available"""
        availability = df.loc[df["id"] == self.hotel_id, "available"].squeeze()
        if availability == "yes":
            return True
        else:
            return False

class SpaHotel(Hotel):
    def spa_booking(self):
        pass


class ReservationTicket:
    def __init__(self, customer_name, hotel_object):
        self.customer_name = customer_name
        self.hotel = hotel_object

    def generate(self):
        content = f"""
        Thank you for your reservation!
        Here is your booking details:
        Name: {self.customer_name}
        Hotel name: {self.hotel.name}
        """
        return content


class CreditCard:
    def __init__(self, number):
        self.number = number

    def validate(self, expiration, cvc, holder):
        card_data = {"number": self.number, "expiration": expiration,
                     "cvc": cvc, "holder": holder}
        if card_data in df_card:
            return True
        else:
            return False


class CreditCardSecurity(CreditCard):
    def authentication(self, given_password):
        password = df_card_security.loc[df_card_security["number"] == self.number, "password"].squeeze()
        if password == given_password:
            return True
        else:
            return False


class SpaReservation:
    def __init__(self, customer_name, hotel_object):
        self.customer_name = customer_name
        self.hotel = hotel_object

    def reserve(self):
        content = f"""
        Thank you for your SPA reservation!
        Here is your SPA booking details:
        Name: {self.customer_name}
        Hotel name: {self.hotel.name}
        """
        return content


print(df)
hotel_ID = input("Enter the id of the Hotel: ")
hotel = SpaHotel(hotel_ID)

if hotel.available():
    credit_card = CreditCardSecurity(number="1234")
    if credit_card.validate(expiration="12/26", cvc="123", holder="JOHN SMITH"):
        input("Enter your Credit card pin: ")
        if credit_card.authentication(given_password="mypass"):
            hotel.book()
            name = input("Enter your name: ")
            reservationTicket = ReservationTicket(customer_name=name, hotel_object=hotel)
            print(reservationTicket.generate())
            spa = input("Do you want to bool a spa reservation? ")
            if spa == "yes":
                hotel.spa_booking()
                spa_reservation = SpaReservation(customer_name=name, hotel_object=hotel)
                print(spa_reservation.reserve())

        else:
            print("pin was wrong")
    else:
        print("the payment had some problem")
else:
    print("the hotel is not free")