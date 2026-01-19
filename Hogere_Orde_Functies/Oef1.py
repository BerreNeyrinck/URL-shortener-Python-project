def make_chocolate_sauce():
    return "zo maak je chocoladesaus!: 1x chocola, 1x saus. Verhit :)"

def make_caramel():
    return "zo maak je caramel!: 1x caramel, 1x saus. verhit :)"

def make_donut(saus):
    print("Zo wordt een donut gemaakt: 1x do, 1x nuts. mix mix mix")
    print(f"de saus: {saus}")

def higher_order_donuts(other_function):
    other_function(make_chocolate_sauce())
    other_function(make_caramel())

higher_order_donuts(make_donut)
