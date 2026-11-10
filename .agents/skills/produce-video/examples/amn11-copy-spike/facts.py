import copy, socket, sys
print(sys.version.split()[0])
class Client:
    def __init__(self):
        self.sock = socket.socket()          # an OS resource (file descriptor)
        self.tags = ["a"]
c = Client()
s = copy.copy(c)
print("shallow: same socket object:", s.sock is c.sock, "same list:", s.tags is c.tags)
c.sock.close()
print("after c.sock.close(): copy's socket fileno =", s.sock.fileno(), "(-1 means closed)")
c2 = Client()
try:
    copy.deepcopy(c2)
except Exception as e:
    print("deepcopy:", type(e).__name__, e)
try:
    copy.copy(c2.sock)
except Exception as e:
    print("copy of socket itself:", type(e).__name__, e)
d = copy.deepcopy({"tags": ["a"]}); print("deepcopy plain data ok:", d)
