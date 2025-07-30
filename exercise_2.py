import pprint; # pprint is use to print the exact code as write in the editor
oxford= {'apple':'common friut',
'ball':'a round object',
'cat':'an animal of the family felidae',
'dog':'meat',
'egg':'spherical object',
'fish':'cool blooded animal',
'goat':'messi',
'house':'building',
'jackal':'a wild animal'}
oxford["dog"] = "a domestic animal"
print(oxford.keys(), oxford.values())
pprint.pprint(oxford)
