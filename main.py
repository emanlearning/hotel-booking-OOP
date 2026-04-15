from operator import truediv

import pandas as pd


df = pd.read_csv("hotels.csv", dtype={"id":str})
df_card = pd.read_csv("cards.csv", dtype=str).to_dict("records")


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


print(df)
hotel_ID = input("Enter the id of the Hotel: ")
hotel = Hotel(hotel_ID)

if hotel.available():
    credit_card = CreditCard(number="1234")
    if credit_card.validate(expiration="12/26", cvc="123", holder="JOHN SMITH"):
        hotel.book()
        name = input("Enter your name: ")
        reservationTicket = ReservationTicket(customer_name=name, hotel_object=hotel)
        print(reservationTicket.generate())
    else:
        print("sorry the payment had some problem")
else:
    print("sorry the hotel is not free")