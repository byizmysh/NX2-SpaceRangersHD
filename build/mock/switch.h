/* SPDX-License-Identifier: GPL-2.0-or-later */
#pragma once
#include <stdint.h>
#include <stddef.h>
typedef uint32_t Result, u32;
typedef uint64_t u64;
typedef int32_t s32;
#define R_FAILED(x) ((x)!=0)
#define R_SUCCEEDED(x) ((x)==0)
enum {HidNpadIdType_No1=0};
