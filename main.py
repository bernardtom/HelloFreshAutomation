"""
----- HELLOFRESH AUTOMATION -----

This program could get ingredients and quantities from a list of recepies by scrapping

You can find in ./ressource the input file 'liste_recette.csv' with all recepies

BERNARD Tom : 25/11/2025
"""

import csv
from recepi import Recipe
from table import Tab


def log(advancement=None,msg=None,url=None,function_name=None,parameter=None,value=None,statut=None):
    """"
    Basic function to log
    """
    string = ''
    if advancement != None:
        string += (' ') + advancement 
    if url != None:
        string += (' ') + url
    if msg != None:
        string += (' ') + msg
    if function_name != None:
        string += (' ') + function_name
    if parameter != None:
        string += (' ') + parameter
    if value != None:
        string += (' ') + value
    if statut != None:
        string += (' ') + str(statut)
    print(string)

### CSV
def get_url(file_path:str)->list:
    url_list = []
    with open(file_path,'r') as csv_file:
        reader = csv.reader(csv_file)

        for url in list(reader):
            url_list.append(url[0])
    return url_list 

def write_csv(file_path:str,tab:Tab)->None:
    with open(file_path,'w') as csv_file:
        writer = csv.DictWriter(csv_file,fieldnames=tab.fieldnames,delimiter=';',lineterminator='\n')
        writer.writeheader()
        for line in tab.tab:
            writer.writerow(line)


def main():
    err=[]
    input_file = './ressources/recipe_list.csv'
    output_file = './ressources/recipes.csv'
    tab = Tab()

    write_csv('./recipes.csv',tab)

    url_list = get_url(input_file)

    for url in url_list:
        try:
            recipe = Recipe(url)
        except Exception as e: 
            print(e)
            err.append(url)
            continue

        advancement = f'{url_list.index(url)+1}/{len(url_list)}'
        log(advancement=advancement,value=recipe.title)
        tab.add_recipe(recipe)

    tab.update()
    write_csv(output_file,tab)
    print(len(err))
    print(err)

if __name__ == '__main__':
    main()