import json

init_data = {'': {'': 0}}
with open ("training_datap1.json", 'w') as file:
    json.dump(init_data, file)
