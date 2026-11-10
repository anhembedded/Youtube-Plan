#include <cstdio>
#include <unistd.h>
#include <fcntl.h>
struct File { int fd; File(const char* p): fd(open(p, O_RDONLY)) {} ~File(){ int r = close(fd); std::printf("close(%d) -> %d\n", fd, r); } };
int main(){ File a("/etc/hostname"); File b = a; /* default copy: copies the number, not the file */ std::printf("a.fd=%d b.fd=%d\n", a.fd, b.fd); }
