class House():
    """Описание дома"""
    def __init__(self, street, number):
        """House"""
        self.street = street
        self.number = number
        self.age = 0

    def build(self):
        """Строить дом"""
        print('Дом на улице '+ self.street + '  номером '+str(self.number) + ' построен ')
    def age_of_house(self, year):
        """Возраст дома"""
        self.age += year
