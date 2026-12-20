/* SPDX-License-Identifier: GPL-2.0-or-later */
#pragma once
#include <switch.h>
typedef struct { u64 handle; } HidNmouseHandle;
typedef struct { u64 sampling_number; int delta_x, delta_y; } HidNmouseStateWithDelta;
enum {HidNmousePointerType_Default=0, HidNmouseType_JoyRight=4};
Result hidInitializeNmouse(void*,size_t,int,int,int);
Result hidFinalizeNmouse(void);
Result hidGetNmouseHandles(HidNmouseHandle*,s32,int,s32*);
Result hidGetNmouseTypeSet(HidNmouseHandle,u32*);
Result hidGetNmouseStatesWithDelta(HidNmouseHandle,HidNmouseStateWithDelta*,size_t,size_t*);
