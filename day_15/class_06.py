# TV

# attributes / properties
# - 619 channel
# - 54 volume

# actions / methods
# - volume_up()
# - set_channel()

# A method is a function that lives in a class


class TV:
    def __init__(self):
        self.volume = 54
        self.channel = 619

    # methods
    def volume_up(self):
        self.volume += 1

    def set_channel(self, channel):
        self.channel = channel


living_room = TV()
bedroom = TV()

print(living_room.volume, living_room.channel)
living_room.volume_up()
living_room.volume_up()
living_room.volume_up()
print(living_room.volume, living_room.channel)
living_room.set_channel(700)
living_room.volume_up()
print(living_room.volume, living_room.channel)
