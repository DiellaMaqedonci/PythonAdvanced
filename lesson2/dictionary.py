contact_info = {
    "Dove": "00528764",
    "Cameron": "00528193"
}

alice_phone = contact_info["Dove"]
print(alice_phone)

contact_info["Dove"] = "00528465"
print(contact_info)

contact_info["Sofia"] = "00528312"
print(contact_info)

del contact_info["Sofia"]
print(contact_info)

keys = contact_info.keys()
print(keys)

values = contact_info.values()
print(values)

items = contact_info.items()
print(items)


contact_information = {
    "Dove": {
        "phone_number": "00528465",
        "email": "dove@gmail.com",
        "address": "36 Green Street",
        "birthday": "23/02/1998"
    },
    "Cameron": {
        "phone_number": "00528193",
        "email": "cameron@gmail.com",
        "address": "20 Main Street",
        "birthday": "19/05/2000"
    },
    "Sofia": {
        "phone_number": "00528312",
        "email": "sofia@gmail.com",
        "address": "46 Saint Luke Street",
        "birthday": "03/09/1997"
    }
}
print(contact_information)