import Pyro4
# Connect to the server using the URI
greeting_uri = "PYRONAME:example.greeting"
greeting = Pyro4.Proxy(greeting_uri)
# Call remote methods
print(greeting.say_hello("Abel"))
print(greeting.say_hello("Kiprono"))
# Get the greeting history from the server
print(f"Greeting history: {greeting.get_history()}")