import numpy as np
from colorFilter import HSVFilter, BGRFilter, cv2

def run(_filter=HSVFilter()):

    cv2.namedWindow("Trackbars")
    colorFil = _filter
    colorFil.create_trackbar()

    # Mở Camera
    cap = cv2.VideoCapture(0)
    while(1):
        # Đọc dữ liệu từ Camera có thể truyền thẳng hình ảnh vào
        _, frame = cap.read()
        # Chuyển từ hệ màu BGR sang HSV
        if (_filter == HSVFilter()):
            img = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        else:
            img = frame

        # Tạo ra trackbars để điều chỉnh dãy màu muốn lọc
        (First_min, Second_min, third_min, First_max, Second_max, third_max, Switch_value) = colorFil.get_trackbar()

        if Switch_value == 0:
            lower_color = np.array([0, 0, 0])
            upper_color = np.array([0, 0, 0])
        else:
            lower_color = np.array([First_min, Second_min, third_min])
            upper_color = np.array([First_max, Second_max, third_max])

        mask = cv2.inRange(img, lower_color, upper_color)
        res = cv2.bitwise_and(frame,frame, mask= mask)

        cv2.imshow('frame',frame)
        cv2.imshow('mask',mask)
        cv2.imshow('res',res)

        k = cv2.waitKey(5) & 0xFF
        if k == 27:
            break

    cv2.destroyAllWindows()