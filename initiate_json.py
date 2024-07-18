import json

init_data = {'': {'': 0}}
with open ("training_data1.json", 'w') as file:
    json.dumps(init_data, file)
