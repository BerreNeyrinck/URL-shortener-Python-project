import math

def create_supplier(delay_factor, price_factor):
    def bestelling(expected_delivery_time, price_estimate):
        print(f"geschatte levertijd: {delay_factor * expected_delivery_time}")
        print(f"geschatte kostprijs: {price_factor * price_estimate}")

    return bestelling

get_offer_from_bol = create_supplier(0.8,1.1)
get_offer_from_amazon = create_supplier(1.2,0.9)
get_offer_from_aliexpress = create_supplier(1.5,0.75)

print("BOL BESTELLING")
get_offer_from_bol(100,100)

print("AMAZONG BESTELLING")
get_offer_from_amazon(100,100)

print("ALI BESTELLING")
get_offer_from_aliexpress(100,100)