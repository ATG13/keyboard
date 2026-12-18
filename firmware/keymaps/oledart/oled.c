// Custom OLED art for the Corne v4.1.
//
// Left half : three giant stacked letters showing the current layer
//             (BAS / NAV / SYM / SPR / GUI / SGU).
// Right half: status panel — CAPS Lock, active modifiers (GUI/ALT/CTL/SFT),
//             and an ATG wordmark.
//
// Frames are pre-rendered in portrait 32x128 user-buffer coordinates by
// firmware/oled-art/generate.py. The QMK OLED driver rotates them onto the
// native 128x32 panels via OLED_ROTATION_270 on both halves.
//
#include QMK_KEYBOARD_H

#include "oled_frames.h"

// Both halves return 270 (90 software rotation + 180 controller flip) so the
// mirrored panel mountings display the same portrait frames upright.
oled_rotation_t oled_init_user(oled_rotation_t rotation) {
    (void)rotation;
    return OLED_ROTATION_270;
}

static int8_t last_left_layer = -1;
static int8_t last_right_status = -1;

static uint8_t current_layer_index(void) {
    uint8_t layer = get_highest_layer(layer_state | default_layer_state);
    if (layer >= OLEDART_LAYER_COUNT) {
        layer = OLEDART_LAYER_COUNT - 1;
    }
    return layer;
}

// Bit 0 CAPS, 1 GUI, 2 ALT, 3 CTL, 4 SFT — matches status_frames_right[].
static uint8_t current_status_index(void) {
    uint8_t state = 0;
    if (host_keyboard_led_state().caps_lock) {
        state |= 1 << 0;
    }

    uint8_t mods = get_mods() | get_weak_mods() | get_oneshot_mods() | get_oneshot_locked_mods();
    if (mods & MOD_MASK_GUI) {
        state |= 1 << 1;
    }
    if (mods & MOD_MASK_ALT) {
        state |= 1 << 2;
    }
    if (mods & MOD_MASK_CTRL) {
        state |= 1 << 3;
    }
    if (mods & MOD_MASK_SHIFT) {
        state |= 1 << 4;
    }
    return state;
}

bool oled_task_user(void) {
    if (is_keyboard_left()) {
        uint8_t layer = current_layer_index();
        if (layer != last_left_layer) {
            oled_write_raw((const char *)layer_frames_left[layer], OLEDART_FRAME_SIZE);
            last_left_layer = layer;
        }
    } else {
        uint8_t status = current_status_index();
        if (status != last_right_status) {
            oled_write_raw((const char *)status_frames_right[status], OLEDART_FRAME_SIZE);
            last_right_status = status;
        }
    }
    return false;
}
