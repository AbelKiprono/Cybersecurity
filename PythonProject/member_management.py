import Pyro4

@Pyro4.expose
class MemberManager:
    def __init__(self):
        self.members = {}

    def register_member(self, member_id, name):
        self.members[member_id] = name
        return f"Member {name} registered successfully!"

    def list_members(self):
        return self.members

def main():
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(MemberManager)
    ns.register("library.member_manager", uri)
    print("MemberManager service ready.")
    daemon.requestLoop()

if __name__ == "__main__":
    main()
