class MenuItem:
    def __init__(self, name):
        self.name = name


class CourseCategory:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add_item(self, item):
        self.items.append(item)


class Menu:
    def __init__(self, is_special=False):
        self.categories = []
        self.is_special = is_special

    def add_category(self, category):
        self.categories.append(category)

    def total_items(self):
        return sum(len(cat.items) for cat in self.categories)

    def items_by_category(self, category_name):
        for cat in self.categories:
            if cat.name == category_name:
                return [item.name for item in cat.items]
        return []


class Restaurant:
    def __init__(self):
        self.menus = []

    def add_menu(self, menu):
        self.menus.append(menu)

    def special_menus(self):
        return [menu for menu in self.menus if menu.is_special]


# Sample usage
starter = CourseCategory("Starter")
starter.add_item(MenuItem("Soup"))
starter.add_item(MenuItem("Salad"))

menu = Menu(is_special=True)
menu.add_category(starter)

restaurant = Restaurant()
restaurant.add_menu(menu)

print("Total Menu Items:", menu.total_items())
print("Starter Items:", menu.items_by_category("Starter"))
print("Special Menus Count:", len(restaurant.special_menus()))
