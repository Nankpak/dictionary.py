contact_list = {'Adam':'09023303033',
'Blaise':'070343829239',
'Tom':'08065443832'}
New = contact_list.copy()
New.popitem()
print(New, contact_list)
print(contact_list.get('Adam'))
contact_list.update({"Amina":"07054125103"})
print(contact_list)
del contact_list["Adam"]
print(contact_list)
contact_list.popitem()
print(contact_list)
print(contact_list.items())
