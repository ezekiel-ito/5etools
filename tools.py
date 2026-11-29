#imports

import json
from pathlib import Path
import pandas as pd
import random as r

#global variables
cr_to_xp = {
#    "0": 10,  # Note: Some harmless CR 0 creatures award 0 XP; commented out because we want to drop cr0 creatures
    "1/8": 25,
    "1/4": 50,
    "1/2": 100,
    "1": 200,
    "2": 450,
    "3": 700,
    "4": 1100,
    "5": 1800,
    "6": 2300,
    "7": 2900,
    "8": 3900,
    "9": 5000,
    "10": 5900,
    "11": 7200,
    "12": 8400,
    "13": 10000,
    "14": 11500,
    "15": 13000,
    "16": 15000,
    "17": 18000,
    "18": 20000,
    "19": 22000,
    "20": 25000,
    "21": 33000,
    "22": 41000,
    "23": 50000,
    "24": 62000,
    "25": 75000,
    "26": 90000,
    "27": 105000,
    "28": 120000,
    "29": 135000,
    "30": 155000,
}

random_magic_item_rarity_dict={
    1:[range(1,55),range(55,92),range(92,101),[],[]],
    2:[range(1,31),range(31,82),range(82,99),range(99,101),[]],
    3:[range(1,12),range(12,35),range(35,71),range(71,94),range(94,101)],
    4:[[],[],range(1,21),range(21,65),range(65,101)]
}
index_to_rarity={0:'common', 1:'uncommon', 2:'rare', 3:'very rare', 4: 'legendary'}

# initialization
bestiary_df=pd.read_csv('bestiary.csv')
items_df=pd.read_csv('items.csv')

# functions
def generate_encounter(xp_budget, df=bestiary_df, isBoss=False):
    xp=xp_budget
    ret=[]
    while xp>0:
        crs=[key for key in cr_to_xp if cr_to_xp[key]<=xp][-3:]
        if isBoss:
            crs=crs[-1:]
        filtered_df=df[df['cr'].isin(crs)]
        monster=filtered_df.loc[r.choice(filtered_df.index)]
        #print(monster)
        ret.append(monster['name'])
        xp-=cr_to_xp[monster['cr']]
    return ret

def random_magic_item_rarity(tier=1):
    rarity=r.randint(1,100)
    for i in range(5):
        if rarity in random_magic_item_rarity_dict[tier][i]:
            rarity=index_to_rarity[i]
            return rarity
    raise

def generate_magic_item(rarity=None,tier=1,n=1,df=items_df):
    if rarity==None:
        return None
    randomRarity=False
    if rarity in ['r','random']:
        randomRarity=True
    ret=[]
    for i in range(n):
        if randomRarity:
            rarity=random_magic_item_rarity(tier)
        filtered_df=df[df['rarity']==rarity]
        ret.append(filtered_df.loc[r.choice(filtered_df.index)]['name'])
    if len(ret)==1:
        return ret[0]
    return ret