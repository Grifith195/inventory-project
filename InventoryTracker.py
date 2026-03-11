class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, item, quantity):
        self.inventory[item] = quantity