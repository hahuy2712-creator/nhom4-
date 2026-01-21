import cv2 as cv
import numpy as np
import time
import math

# Kích thước ảnh
size = 600
center = (size//2, size//2)
radius = 250

# Số La Mã
roman_nums = ["XII","I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"]

while True:
    # ===== NỀN TÍM =====
    img = np.ones((size, size, 3), dtype=np.uint8)
    img[:] = (255,0,0)   # tím (BGR)

    # ===== MẶT ĐỒNG HỒ =====
    cv.circle(img, center, radius, (255,255,255), 4)
    
    # ===== VẠCH PHÚT =====
    for i in range(60):
        angle = math.radians(i * 6 - 90)
        x1 = int(center[0] + (radius-10) * math.cos(angle))
        y1 = int(center[1] + (radius-10) * math.sin(angle))

        length = 15 if i % 5 == 0 else 7
        x2 = int(center[0] + (radius-10-length) * math.cos(angle))
        y2 = int(center[1] + (radius-10-length) * math.sin(angle))

        cv.line(img, (x1,y1), (x2,y2), (0,0,0), 2)

    # ===== SỐ LA MÃ =====
    for i in range(12):
        angle = math.radians(i * 30 - 90)
        x = int(center[0] + (radius-40) * math.cos(angle))
        y = int(center[1] + (radius-40) * math.sin(angle))

        color = (
            (i*40) % 255,
            (255 - i*20) % 255,
            (i*60) % 255
        )

        cv.putText(img, roman_nums[i], (x-20, y+10),
                   cv.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

    # ===== LẤY THỜI GIAN =====
    t = time.localtime()
    sec = t.tm_sec
    minute = t.tm_min
    hour = t.tm_hour % 12

    # ===== GÓC KIM =====
    sec_angle = math.radians(sec * 6 - 90)
    min_angle = math.radians(minute * 6 + sec*0.1 - 90)
    hour_angle = math.radians(hour * 30 + minute*0.5 - 90)

    # ===== KIM GIÂY =====
    sec_x = int(center[0] + (radius-30) * math.cos(sec_angle))
    sec_y = int(center[1] + (radius-30) * math.sin(sec_angle))
    cv.line(img, center, (sec_x, sec_y), (0,0,255), 2)

    # ===== KIM PHÚT =====
    min_x = int(center[0] + (radius-60) * math.cos(min_angle))
    min_y = int(center[1] + (radius-60) * math.sin(min_angle))
    cv.line(img, center, (min_x, min_y), (0,255,0), 4)

    # ===== KIM GIỜ =====
    hour_x = int(center[0] + (radius-120) * math.cos(hour_angle))
    hour_y = int(center[1] + (radius-120) * math.sin(hour_angle))
    cv.line(img, center, (hour_x, hour_y), (0,255,0), 6)

    # ===== TÂM =====
    cv.circle(img, center, 8, (0,0,0), -1)

    cv.imshow("Clock", img)

    if cv.waitKey(1) == 27:
        break

cv.destroyAllWindows()
