guest_list = ['Eric', 'Jenny', 'Sam', 'Max', 'Steph']
for items in guest_list:
    print(f"I would like to invite {items} for dinner at our place.")

print(f"Hey guys {items[2]} couldn't make for dinner. Will miss you {items[2]}.")

guest_list.remove('Sam')
new_guest_list = guest_list.append("Henry")

for i in new_guest_list:
    print(f"I would like to invite {i} for dinner at our place.")