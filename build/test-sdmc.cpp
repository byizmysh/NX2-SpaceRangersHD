/* SPDX-License-Identifier: GPL-2.0-or-later */
// Run from a temporary POSIX directory containing a synthetic sdmc: volume.
// The user profile in this test must be a scratch directory.
#include <CFile.hpp>
#include <CException.hpp>
#include <array>
#include <cassert>
#include <filesystem>
#include <iostream>
#include <cerrno>
#include <fcntl.h>
#include <sys/stat.h>
#include <unistd.h>

// Linux test executable only. Reproduce the exact status error from the
// console while still allowing a second read-only handle on the archive.
static bool simulateStatusError = false;
extern "C" int stat(const char* path, struct stat* st) noexcept {
    if (simulateStatusError && std::string_view(path).ends_with("/DATA/robots.pkg")) {
        errno = EIO;
        return -1;
    }
    return ::fstatat(AT_FDCWD, path, st, 0);
}

int main() {
    namespace fs = std::filesystem;
    const fs::path data("sdmc:/switch/SpaceRangersHD/game");
    const fs::path write("sdmc:/switch/SpaceRangersHD/user");
    const fs::path pack("DATA/robots.pkg");
    assert(fs::is_regular_file(data / pack));
    assert(!fs::exists(write / "path-check.bin"));
    try {
        Matrix::IO::File host(data / pack, Matrix::IO::OpenMode::Read);
        simulateStatusError = true;
        std::error_code ec;
        assert(!fs::exists(data / pack, ec) && ec == std::errc::io_error);
        Base::FileEnvironment files(data, write, std::array<fs::path, 1>{pack});
        simulateStatusError = false;
        assert(host.size()==fs::file_size(data / pack) && host.tell()==0);
        std::cout << "PASS package mounted despite simulated stat EIO, host reader intact\n";
        if (Base::CFile::DataRoot()!=data || Base::CFile::WriteRoot()!=write) {
            std::cerr << "FAIL: a volume path got a working-directory prefix: "
                      << Base::CFile::DataRoot() << ", " << Base::CFile::WriteRoot() << '\n';
            return 1;
        }
        for (auto name : {L"DATA/robots.pkg", L"sdmc:/switch/SpaceRangersHD/game/DATA/robots.pkg"}) {
            Base::CFile f(name);
            f.OpenRead();
            assert(f.SizeFull() == fs::file_size(data / pack));
            f.Close();
        }
        const unsigned magic = 0xdea753bc;
        Base::CFile output(L"sdmc:/switch/SpaceRangersHD/user/path-check.bin");
        output.Create();
        output.Write(&magic,sizeof(magic));
        output.Close();
        assert(fs::file_size(write / "path-check.bin")==sizeof(magic));
        fs::remove(write / "path-check.bin");
        Matrix::Assets::Package assets(data / pack);
        size_t count=0, bytes=0;
        for (auto& entry : assets.entries()) {
            auto payload = assets.read(entry.path);
            assert(payload.size() == entry.size);
            ++count;
            bytes+=payload.size();
        }
        assert(count>0);
        std::cout << "PASS sdmc: game/user, relative and absolute files, "
                  << count << " robot resources, " << bytes << " decoded bytes\n";
    } catch (const Base::CException& err) {
        std::wcerr << err.Info() << '\n';
        return 2;
    }
}
