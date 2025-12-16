import Pyro4
import json
@Pyro4.expose
class Greeting:
    def __init__(self):
        self.history = self.load_history()
    def say_hello(self, name):
        self.history.append(name)
        self.save_history()
        return f"Hello, {name}!"
    def get_history(self):
        return self.history
    def load_history(self):
        try:
            with open("history.json", "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []
    def save_history(self):
        with open("history.json", "w") as file:
            json.dump(self.history, file)
# Setup the daemon and the name server
daemon = Pyro4.Daemon()
ns = Pyro4.locateNS()
# Register objects
greeting_uri = daemon.register(Greeting)
# Register objects with the name server
ns.register("example.greeting", greeting_uri)
print("Server is ready...")
# Start the server's request loop
daemon.requestLoop()