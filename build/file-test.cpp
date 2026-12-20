/* SPDX-License-Identifier: GPL-2.0-or-later */
#include <MatrixPlatform/File.hpp>
#include <array>
#include <cassert>
#include <thread>
#include <vector>
#include <iostream>
using namespace Matrix::IO;
int main() {
    File file("test.bin",OpenMode::Create);
    std::array<uint8_t,4096> buf{};
    for(int i=0;i<64;i++){buf.fill(i); file.write(buf);}
    assert(file.size()==64*4096);
    file.seek(500);
    std::vector<std::thread> v;
    for(int k=0;k<6;k++) v.emplace_back([&file,k] {
        std::array<uint8_t,4096> readbuf{};
        for(int i=0;i<4000;i++){
            int b=(17*i+k*7)%63;
            file.readAt(b*4096+512,readbuf);
            for(size_t t=0;t<4096;t++) assert(readbuf[t]==b+(t>=3584));
        }
    });
    for(auto& thread:v) thread.join();
    assert(file.tell()==500);
    file.seek(-5,SeekOrigin::End); bool caught=false;
    try{file.read(buf);}catch(std::runtime_error const&){caught=true;}
    assert(caught);
    std::cout << "OK 24000 overlapping reads, 6 threads, cursor + EOF\n";
}
