
// Placeholder C++ helper - compile as needed and call via subprocess or CPython extension.
#include <string>
#include <iostream>
#include <functional>
int main(int argc, char** argv){
    if(argc<2){ std::cout << "usage: fast_hash <string>\n"; return 1; }
    std::string s = argv[1];
    std::hash<std::string> h;
    std::cout << h(s) << std::endl;
    return 0;
}
