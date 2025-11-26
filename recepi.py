import requests
from bs4 import BeautifulSoup
### Viriables for scraping
PREP_ID = 'recipe-detail.preparation-time'
COOK_ID = 'recipe-detail.cooking-time'
ING_ID = 'recipe-detail.ingredients'
TAGS_ID = 'recipe-description-tag'

INGREDIENT_CLASS = 'sc-54d3413f-0 fQwNKo'
QUANTITE_CLASS = 'sc-54d3413f-0 hvELYs'

class Recipe():
    """
    Basic class for a recipe
    url                 : str               : url of the recipe
    soup                : BeautifulSoup     : html parser object
    title               : str
    preparation_time    : str
    ingredients         : list[dict]        : [{ingredient :..., quantite :...},{...}]

    """
    def __init__(self,url:str):
        self.url = url
        self.soup = self.get_soup(url)
        self.title = self.get_title()
        self.preparation_time = 0
        self.ingredients = self.get_ingredients()

    def get_soup(self,url:str):
        """
        Get html paser object
        """
        resp = requests.get(url)
        html = resp.content
        soup = BeautifulSoup(html, 'html.parser')
        return soup
    
    def get_title(self) -> str:
        """
        Get title of recipe
        """
        title = self.soup.title.string.split('|')[0]
        return title
    
    def get_vege_tag(self) -> str:
        """
        Get vegetarian tags
        """
        tags = self.soup.find_all('div', attrs={'data-test-id' : TAGS_ID},class_='sc-54d3413f-0 iKiNaM')
        return tags
    
    def get_ingredients(self)->list[dict]:
        """
        Get ingredients of the recipe
        """
        ingredients=[] ### Create output variable

        ingredient_paragraphes = self.soup.find_all(class_=INGREDIENT_CLASS)

        for p in ingredient_paragraphes:
            ### INGREDIENTS
            ingredient = p.string

            ### QUANTITES / UNITE
            quantite_label = p.find_previous(class_=QUANTITE_CLASS)
            if 'selon le goût' not in quantite_label.string and 'à votre convenance' not in quantite_label.string:
                quantite_split = quantite_label.string.split(" ")
                try:
                    match quantite_split[0]:
                        case '½': quantite = str(0.5).replace('.',',')
                        case '⅓': quantite = str(0.33).replace('.',',')
                        case '¼': quantite = str(0.25).replace('.',',')
                        case _ : quantite = str(float(quantite_split[0])).replace('.',',')
                    unite = quantite_split[1]
                except: 
                    #log(msg='ERROR quantite process',parameter='quantite',value=f'{ingredient} : {quantite_label.string}', url=self.url)
                    quantite = 'None'
                    unite = 'None'
            else: 
                quantite = 'selon le goût'
                unite = 'None'

            ingredients.append({'ingredient' : f'{ingredient} \r{unite}',
                                'quantite'   : quantite})
        return(ingredients)

 