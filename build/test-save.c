/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Compile with save.c and GNU ld --wrap to test the SD failure paths. */
#include <assert.h>
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <stdlib.h>
#include <sys/stat.h>
int sr_commit_save(const char*,const char*,int);
int __real_rename(const char*,const char*);
ssize_t __real_write(int,const void*,size_t);
static int deny_rename, fail_write, write_number,short_write;
int __wrap_rename(const char *a,const char *b) {
    if (deny_rename) {errno=ENOENT;return -1;}
    return __real_rename(a,b);
}
ssize_t __wrap_write(int f,const void *p,size_t n) {
    if (fail_write && ++write_number==fail_write) {errno=ENOSPC;return -1;}
    return __real_write(f,p,(short_write && n>3)?3:n);
}
static void put(const char* name, unsigned char c) {
    FILE *f=fopen(name,"wb"); assert(f);
    for(int i=0;i<20003;i++) assert(fputc(c,f)==c);
    assert(!fclose(f));
}
static void expect(const char *name,int c) {
    FILE *f=fopen(name,"rb"); assert(f);
    for(int i=0;i<20003;i++) assert(fgetc(f)==c);
    assert(fgetc(f)==EOF && !ferror(f)); fclose(f);
}
int main(void){
    char dir[]="./test-save.XXXXXX";
    assert(mkdtemp(dir) && !chdir(dir));
    const char *slot="Центр рейнджеров Тополь.sav";
    put("save.tmp",1);
    assert(!sr_commit_save("save.tmp",slot,0)); expect(slot,1);
    put("save.tmp",2); deny_rename=1;short_write=1;
    assert(!sr_commit_save("save.tmp",slot,0));expect(slot,2);assert(access("save.tmp",F_OK));
    short_write=0;
    put("save.tmp",3); write_number=0;fail_write=4;
    assert(sr_commit_save("save.tmp",slot,0)==ENOSPC);
    expect(slot,2);expect("save.tmp",3);
    write_number=0;fail_write=1;
    assert(sr_commit_save("save.tmp",slot,0)==ENOSPC);
    expect(slot,2);expect("save.tmp",3);
    fail_write=0; deny_rename=0;
    assert(!sr_commit_save(slot,"QuickSave2.sav",1));expect(slot,2);expect("QuickSave2.sav",2);
    assert(!sr_commit_save("save.tmp",slot,0));expect(slot,3);
    assert(sr_commit_save("save.tmp",slot,0)!=0);expect(slot,3);
    unlink(slot);unlink("QuickSave2.sav");assert(!chdir("..") && !rmdir(dir));
    puts("PASS new save, Unicode, overwrite, ENOENT on rename, short writes, ENOSPC in backup and commit, rollback, rotation, missing source");
}
