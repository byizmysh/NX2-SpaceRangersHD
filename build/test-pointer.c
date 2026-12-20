/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Host-only test for filtering, resynchronisation and summing HID motion. */
#include <assert.h>
#include <string.h>
#include <switch2/services/nmouse.h>
#include "pointer.c"
static int fail = 1, online = 1;
static HidNmouseStateWithDelta report[3] = {{8,1,1},{7,15,-9},{6,-3,3}};
Result hidInitializeNmouse(void *buf, size_t n, int w, int h, int t) { return fail; }
Result hidFinalizeNmouse(void) { return 0; }
Result hidGetNmouseHandles(HidNmouseHandle *p,s32 n,int id,s32 *count){
    assert(n==2); p[0].handle=1; p[1].handle=2; *count=online ? 2 : 0; return 0;
}
Result hidGetNmouseTypeSet(HidNmouseHandle h,u32 *t){*t=h.handle==2?4:2;return 0;}
Result hidGetNmouseStatesWithDelta(HidNmouseHandle h,HidNmouseStateWithDelta *s,size_t n,size_t *total){
    assert(h.handle==2 && n>=3); memcpy(s,report,sizeof(report)); *total=3;return 0;
}
int main(void){
    double x,y;
    sr_mouse_toggle(1280,720);
    assert(!sr_mouse_motion(&x,&y) && x==0 && y==0);
    fail=0; sr_mouse_toggle(1280,720);
    assert(sr_mouse_motion(&x,&y) && x==0 && y==0);
    for(int i=0;i<3;i++)report[i].sampling_number+=2;
    assert(sr_mouse_motion(&x,&y) && x==16 && y==-8);
    assert(sr_mouse_motion(&x,&y) && x==0 && y==0);
    online=0; assert(!sr_mouse_motion(&x,&y));
    online=1; report[0].sampling_number+=5;
    assert(sr_mouse_motion(&x,&y) && x==0 && y==0);
    sr_mouse_reset(); report[0].sampling_number++;
    assert(sr_mouse_motion(&x,&y) && x==0 && y==0);
    sr_mouse_toggle(1280,720);
    assert(!sr_mouse_motion(&x,&y));
    puts("PASS Nmouse simulated failure, right-device filter, deltas, duplicate, reconnect, keyboard reset, off");
}
