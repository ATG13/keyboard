VIA_ENABLE         = yes
VIAL_ENABLE        = yes
VIALRGB_ENABLE     = yes
ENCODER_MAP_ENABLE = yes

# Custom OLED art (status + layer displays) — see oled.c / oled_frames.h.
OLED_ENABLE = yes
OLED_DRIVER = ssd1306
SRC += oled.c
