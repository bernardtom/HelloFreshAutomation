
from recepi import Recipe

class Tab():
    """
    Class used to compute datas from scrapping and generate a table for saving
    fieldnames              : str           : header of csv file
    ingredient_names        : str           : new header with only all ingredients
    recepies                : list          : list of recepies added
    tab                     : list[dict]    : [{Header_1 : Value_1, ...0} ,{Header_1 : Value_2, ...0} ...]
    """
    def __init__(self):
        self.fieldnames = ['Recipes','Liens','Selection']
        self.ingredient_names = []
        self.recipes = []
        self.tab = []

    def add_recipe(self,recipe:Recipe):
        """
        Add a recipe in the list
        """
        self.recipes.append(recipe)
        for ingredient in recipe.ingredients:
            if ingredient['ingredient'] not in self.ingredient_names: ### Do not add a value already present in the list
                self.ingredient_names.append(ingredient['ingredient'])
        
    def update(self):
        """
        Add all recipes in the tab variable
        """
        self.ingredient_names.sort()
        self.fieldnames.extend(self.ingredient_names)
        for recipe in self.recipes:
            line = {'Recipes':recipe.title,
                    'Liens':recipe.url,
                    'Selection': 0
                    }
            for ingredient in recipe.ingredients:
                line[ingredient['ingredient']] = str(ingredient['quantite'])

            self.tab.append(line)
