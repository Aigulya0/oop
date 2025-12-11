class Flower:
    def __init__(self, name, price):
        self.name = name            
        self.__price = price        

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена должна быть положительной!")



class Bouquet:
    def __init__(self):
        self.flowers = []

    def add_flower(self, flower):
        self.flowers.append(flower)

    def total_price(self):
        return sum(f.get_price() for f in self.flowers)

class Store:
    def __init__(self):
        self.products = []

    def add_product(self, product):   # product может быть Flower или Bouquet
        self.products.append(product)

    def show_products(self):
        for p in self.products:
            if isinstance(p, Flower):
                print(f"Flower: {p.name} — {p.get_price()} som")
            elif isinstance(p, Bouquet):
                print(f"Bouquet — {len(p.flowers)} flowers — Total: {p.total_price()} som")



rose = Flower("Rose", 150)
tulip = Flower("Tulip", 100)
orchid = Flower("Orchid", 200)


bouquet = Bouquet()
bouquet.add_flower(rose)
bouquet.add_flower(tulip)
bouquet.add_flower(orchid)

store = Store()
store.add_product(rose)
store.add_product(tulip)
store.add_product(bouquet)


store.show_products()















