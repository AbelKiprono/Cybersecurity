import os
import shutil

# List of simulated file server directories
servers = ['server1/', 'server2/']

def replicate_file(filename, content):
    # Write the file with given content to all servers (simulate replication)
    for server in servers:
        os.makedirs(server, exist_ok=True)  # Create server folder if it doesn't exist
        with open(server + filename, 'w') as f:
            f.write(content)

def read_file(filename):
    cache_path = 'cache/' + filename  # Local cache path for the file

    # If file exists in local cache, read and return it
    if os.path.exists(cache_path):
        print("Reading from cache")
        return open(cache_path).read()

    # Otherwise, check each server for the file
    for server in servers:
        path = server + filename
        if os.path.exists(path):
            print(f"Reading from {server}")
            os.makedirs('cache/', exist_ok=True)  # Ensure cache folder exists
            shutil.copy(path, cache_path)         # Copy file to local cache
            return open(path).read()

    # If file not found on any server or cache
    return "File not found."

# Example usage:
replicate_file('notes.txt', 'Distributed Systems Notes')
print(read_file('notes.txt'))  # Reads from server first, then from cache on repeated calls
