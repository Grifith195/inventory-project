class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, item, quantity):
        self.inventory[item] = quantity

    def checkStockLevel(self, item):
        return self.inventory.get(item, 0)
    def alertLowStock(self, item):
    if self.inventory.get(item, 0) < 5:
        return "Low stock alert!"