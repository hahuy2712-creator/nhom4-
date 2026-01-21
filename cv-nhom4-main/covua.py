import cv2 as cv
import numpy as np

# Kích thước bàn cờ
board_size = 8          # 8x8
cell_size = 80          # kích thước mỗi ô (pixel)

# Kích thước ảnh
img_size = board_size * cell_size

# Tạo ảnh màu (đen ban đầu)
chessboard = np.zeros((img_size, img_size, 3), dtype=np.uint8)

# Vẽ bàn cờ
for row in range(board_size):
    for col in range(board_size):
        if (row + col) % 2 == 0:
            # Ô trắng
            chessboard[
                row*cell_size:(row+1)*cell_size,
                col*cell_size:(col+1)*cell_size
            ] = (0, 0, 255)  # BGR

# Hiển thị ảnh
cv.imshow("Chessboard", chessboard)
cv.waitKey(0)
cv.destroyAllWindows()
