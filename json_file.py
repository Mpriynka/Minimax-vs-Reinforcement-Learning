import json

# Sample dictionary
my_dict = {"name": "Alice", "age": 30, "city": "New York"}

# Convert to JSON string
json_string = json.dumps(my_dict, indent=4)  # indent for readability (optional)

# Print the JSON string
print(json_string)

##########################

import json

# Sample dictionary
my_dict = {"name": "Alice", "age": 30, "city": "New York"}

# Open a file for writing (replace "data.json" with your desired filename)
with open("data.json", "w") as outfile:

  # Write the dictionary to the file
  json.dump(my_dict, outfile, indent=4)

#Use json.dumps() if you need the JSON data as a string for further processing or transmission.
#Use json.dump() if you want to directly save the data to a JSON file for storage or later use.
