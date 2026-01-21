
import numpy as np
import cv2 as cv

M = 1024
N = 768

img = np.zeros((N,M), dtype=np.uint8)

cv.line(img, (0,0), (M-1, N-1), 255)

cv.imshow('image', img )
if cv.waitKey(0) == 27:
    cv.destroyAllWindows()

#Sử dụng CV vẽ một đường tròn trùng tâm với tâm của ảnh, có bán kính là 100, màu trắng, độ dày 2 pixel.import matplotlib.pyplot as plt
import numpy as np
import cv2 as cv

M = 1024
N = 768

img = np.zeros((N,M), dtype=np.uint8)

cv.line(img, (0,0), (M-1, N-1), 255)
cv.circle(img, (M//2,N//2), 300, 125, 10)

cv.imshow('image', img )
if cv.waitKey(0) == 27:
    cv.destroyAllWindows()

#Sử dụng CV vẽ một đường tròn trùng tâm với tâm của ảnh, có bán kính là 100, màu trắng, độ dày 2 pixel.
m = 10
n = 13
c = 34
import cv2 as cv
import numpy as np

m = 400
n = 400

cl_img = np.zeros((n, m, 3), dtype=np.uint8)

# NỀN TRẮNG
cl_img = np.ones((n, m, 3), dtype=np.uint8) * 255

# Ô đen
cl_img[0:50,   50:100]   = 0
cl_img[0:50,   150:200] = 0
cl_img[0:50,   250:300] = 0
cl_img[0:50,   350:400] = 0

cl_img[50:100, 0:50]    = 0
cl_img[50:100, 100:150] = 0
cl_img[50:100, 200:250] = 0
cl_img[50:100, 300:350] = 0

cl_img[100:150, 50:100]   = 0
cl_img[100:150, 150:200] = 0
cl_img[100:150, 250:300] = 0
cl_img[100:150, 350:400] = 0

cl_img[150:200, 0:150]    = 0
cl_img[150:200, 100:250] = 0
cl_img[150:200, 200:300] = 0
cl_img[150:200, 300:400] = 0

cl_img[150:200, 0:50]    = 0
cl_img[150:200, 100:150] = 0
cl_img[150:200, 200:250] = 0
cl_img[150:200, 300:350] = 0

cl_img[150:200, 0:50]    = 0
cl_img[150:200, 100:150] = 0
cl_img[150:200, 200:250] = 0
cl_img[150:200, 300:350] = 0

cv.imshow('color image', cl_img)
cv.waitKey(0)
cv.destroyAllWindows()