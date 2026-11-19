from menu import menu


def get_price(name):
    return menu[name]


def total(order):
    result = 0
    for name, n in order.items():
        price = menu[name]
        pay_amount = price * n
        result += pay_amount
    return result


def apply_discount(amount, percent):
    return amount * (1 - percent / 100)
