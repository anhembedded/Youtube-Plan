"""AMN-11 spike (EPIC-008B, D-042): deep copy vs shallow copy of an object that holds a socket.

Layer 1, the engineering model (CH-4 model card below): objects, references, an OS resource.
Layer 2, the simulation: STEPS, each a full state (visible nodes, edges, statuses, caption, code).
The renderer (manim_scene.py or pillow_render.py) only draws these states; it holds no logic.

Model card (AMN-11 CH-4)
- Model ID: AMN11-M01 copy-and-ownership
- Purpose: show why copying an object does not copy the outside resource it holds
- System boundary: one Python process (memory) and the OS / network beneath it
- Components: Client object, its list field, its socket object, the OS connection
- Variables: which object each reference points to; socket open or closed
- Initial conditions: one Client with an open socket (fd 3) and a list ["a"]
- Assumptions: CPython 3.13 copy module semantics; C++ class with a raw fd and the default copy constructor
- Transition rules: copy.copy shares references; close() on the shared socket closes it for every holder;
  copy.deepcopy recurses and fails on the socket (TypeError); C++ default copy duplicates the fd number
- Expected behaviour: verified by running facts.py and fd.cpp (2026-11-10): shallow copy shares the socket,
  close() shows fileno -1 in the copy, deepcopy raises "cannot pickle 'socket' object", C++ second close() returns -1
- Validation method: the runnable code beside this file; outputs pasted into the spike report
- Known limitations: other languages differ (Java clone, JS structuredClone, Go value copy); a class may define
  __deepcopy__ or a copy constructor that opens a new connection: then the copy owns a new resource
"""
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Node:
    id: str
    label: str
    layer: str            # 'mem' (program memory) or 'os' (operating system / network)
    pos: tuple            # layout in scene units (x, y), y up; frame 9 x 16

NODES = {
    'client': Node('client', 'client', 'mem', (-2.3, 3.2)),
    'copy':   Node('copy', 'copy', 'mem', (2.3, 3.2)),
    'tags':   Node('tags', '["a"]', 'mem', (-2.3, 0.6)),
    'tags2':  Node('tags2', '["a"] mới', 'mem', (2.3, 0.6)),
    'sock':   Node('sock', 'socket fd=3', 'mem', (0.0, -1.6)),
    'conn':   Node('conn', 'kết nối TCP', 'os', (0.0, -4.6)),
}

@dataclass
class State:
    nodes: list
    edges: list                        # (src, dst)
    status: dict = field(default_factory=dict)   # node -> 'ok' | 'shared' | 'closed' | 'error' | 'new'
    caption: str = ''
    code: str = ''
    banner: str = ''                   # an error or result line
    seconds: float = 4.0

BASE_EDGES = [('client', 'tags'), ('client', 'sock'), ('sock', 'conn')]
STEPS = [
    State(['client', 'tags', 'sock', 'conn'], BASE_EDGES, {}, 'Một đối tượng giữ một socket', 'client = Client()', '', 4.0),
    State(['client', 'copy', 'tags', 'sock', 'conn'], BASE_EDGES + [('copy', 'tags'), ('copy', 'sock')],
          {'tags': 'shared', 'sock': 'shared'}, 'Shallow copy:\ndùng chung, không chép', 'copy = copy.copy(client)', '', 4.5),
    State(['client', 'copy', 'tags', 'sock', 'conn'], [('client', 'tags'), ('client', 'sock'), ('copy', 'tags'), ('copy', 'sock')],
          {'tags': 'shared', 'sock': 'closed', 'conn': 'closed'}, 'Bản gốc đóng socket…\nbản sao cũng mất kết nối',
          'client.sock.close()', 'copy.sock.fileno()  →  -1', 4.5),
    State(['client', 'copy', 'tags', 'tags2', 'sock', 'conn'], BASE_EDGES + [('copy', 'tags2')],
          {'tags2': 'new', 'sock': 'error'}, 'Deep copy: chép được dữ liệu,\nkhông chép được kết nối',
          'copy = copy.deepcopy(client)', "TypeError: cannot pickle 'socket' object", 5.0),
    State(['client', 'copy', 'sock', 'conn'], [('client', 'sock'), ('copy', 'sock'), ('sock', 'conn')],
          {'sock': 'error'}, 'C++: copy mặc định\nchỉ chép con số fd',
          'File b = a;   // a.fd = b.fd = 3', 'close(3) → 0   close(3) → -1', 5.0),
]
INSIGHT = 'Copy không phải\nchép bộ nhớ.\n\nCopy là chuyện\nai sở hữu\ntài nguyên.'
