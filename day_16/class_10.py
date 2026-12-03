# class Ticket:
#     issued = 0  # shared by every ticket

#     def __init__(self, event):
#         Ticket.issued += 1  # update the CLASS attribute
#         self.number = Ticket.issued
#         self.event = event


# t1 = Ticket("Concert")
# t2 = Ticket("Match")
# t3 = Ticket("Concert")

# print(t1.number)
# print(t2.number)
# print(t3.number)

# print(Ticket.issued)


class Order:
    order_count = 0

    def __init__(self, food):
        Order.order_count += 1  # update the CLASS attribute
        self.number = Order.order_count
        self.food = food


for i in range(1000):
    order = Order(f"Order {i}")

print(Order.order_count)
