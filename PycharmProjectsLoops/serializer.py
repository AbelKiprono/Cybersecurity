import json

def serialize_data(data):
    """Convert Python dictionary to JSON string."""
    return json.dumps(data, indent=4)

def deserialize_data(json_str):
    """Convert JSON string to Python dictionary."""
    return json.loads(json_str)

# Example Usage
data = {"name": "John Doe", "email": "johndoe@example.com"}
json_data = serialize_data(data)
print(json_data)

parsed_data = deserialize_data(json_data)
print(parsed_data)