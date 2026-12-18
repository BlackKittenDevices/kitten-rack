/* SPDX-License-Identifier: GPL-3.0-only */
/* The flash parts the firmware writes to (firmware/hal/fm1_flash_id.h): the Puya P25Q80 and the UC25HQ80, nothing else. */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include "../hal/fm1_flash_id.h"

int main(void)
{
    assert(FL_JEDEC_OK(0x856014u));                 /* Puya P25Q80, the first FM-1s */
    assert(FL_JEDEC_OK(0xB36014u));                 /* UC25HQ80, the FM-1s sold from late 2026 */
    assert(!FL_JEDEC_OK(0xEF4014u));                /* another 1 MiB part (Winbond W25Q80): left alone */
    assert(!FL_JEDEC_OK(0u) && !FL_JEDEC_OK(0xFFFFFFu));   /* no answer from the bus */
    puts("ok   flash ids: P25Q80 and UC25HQ80 known, anything else left alone");
    return 0;
}
