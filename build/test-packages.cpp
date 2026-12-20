/* SPDX-License-Identifier: GPL-2.0-or-later */
#include <Pack.hpp>
#include <filesystem>
#include <iostream>
#include <stdexcept>
int main(int argc, char **argv){
    unsigned passed=0;
    std::uint64_t total=0,files=0;
    for(int i=1;i<argc;++i) {
        auto path=std::filesystem::path(argv[i]);
        std::uint64_t bytes=0;
        try {
            Matrix::Assets::Package assets(path);
            for(const auto& item:assets.entries()) {
                auto data=assets.read(item.path);
                if (data.size()!=item.size) throw std::runtime_error("Wrong length: "+item.path);
                bytes+=data.size();
            }
            files+=assets.entries().size();
            total+=bytes;
            ++passed;
            std::cout << "OK " << path.filename() << ' ' << assets.entries().size() << ' ' << bytes << std::endl;
        } catch (const std::exception& e) {
            std::cerr << "FAIL " << path.filename() << ' ' << e.what() << std::endl;
        }
    }
    std::cout << passed << " packages, " << files << " resources, " << total << " bytes decoded\n";
    return (passed && passed==unsigned(argc-1))?0:1;
}
