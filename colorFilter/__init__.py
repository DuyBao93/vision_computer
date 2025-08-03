import cv2
import numpy as np

# H viết tắt của từ HUE có nghĩa là vùng màu
# S Viết tắt của từ SATURATION có nghĩa là độ bảo hòa màu .
# V viết tắt của chữ VALUE có nghĩ là giá trị hay độ sáng của màu sắc.
class _ColorspaceFilter:

    # return (Hue_min, Saturation_min, Value_min, Hue_max, Saturation_max, Value_max, Switch_value)
    def __init__(self):
        self.name = np.array(self.channel_names)
        self.lower = np.array(self.channel_mins)
        self.upper = np.array(self.channel_maxes)
        self.switch = '0 : Mặc định \n1 : Tùy Chỉnh'

    def _update_lower(self, channel, pos):
        self.lower[channel] = pos

    def _update_upper(self, channel, pos):
        self.upper[channel] = pos

    def nothing(x):
        pass

    def create_trackbar(self):
        # Tạo Trackbars
        cv2.createTrackbar(self.name[0] + "_min", "Trackbars", self.lower[0], self.upper[0], self.nothing)
        cv2.createTrackbar(self.name[1] + "_min", "Trackbars", self.lower[1], self.upper[1], self.nothing)
        cv2.createTrackbar(self.name[2] + "_min", "Trackbars", self.lower[2], self.upper[2], self.nothing)
        cv2.createTrackbar(self.name[0] + "_max", "Trackbars", self.upper[0], self.upper[0], self.nothing)
        cv2.createTrackbar(self.name[1] + "_max", "Trackbars", self.upper[1], self.upper[1], self.nothing)
        cv2.createTrackbar(self.name[2] + "_max", "Trackbars", self.upper[2], self.upper[2], self.nothing)
        cv2.createTrackbar(self.switch , 'Trackbars', 1, 1, self.nothing)

    def get_trackbar(self):
        first_min = cv2.getTrackbarPos(self.name[0] + "_min", "Trackbars")
        second_min = cv2.getTrackbarPos(self.name[1] + "_min", "Trackbars")
        third_min = cv2.getTrackbarPos(self.name[2] + "_min", "Trackbars")
        first_max = cv2.getTrackbarPos(self.name[0] + "_max", "Trackbars")
        second_max = cv2.getTrackbarPos(self.name[1] + "_max", "Trackbars")
        third_max = cv2.getTrackbarPos(self.name[2] + "_max", "Trackbars")
        switch_value = cv2.getTrackbarPos(self.switch, 'Trackbars')
        return (first_min, second_min, third_min, first_max, second_max, third_max, switch_value)


class BGRFilter(_ColorspaceFilter):
    channel_names = ["B", "G", "R"]
    channel_mins = [0, 0, 0]
    channel_maxes = [255, 255, 255]


class HSVFilter(_ColorspaceFilter):
    channel_names = ["H", "S", "V"]
    channel_mins = [0, 0, 0]
    channel_maxes = [180, 255, 255]


class HLSFilter(_ColorspaceFilter):
    channel_names = ["H", "L", "S"]
    channel_mins = [0, 0, 0]
    channel_maxes = [180, 255, 255]


class LabFilter(_ColorspaceFilter):
    channel_names = ["L", "a", "b"]
    channel_mins = [0, 1, 1]
    channel_maxes = [255, 255, 255]


class LuvFilter(_ColorspaceFilter):
    channel_names = ["L", "u", "v"]
    channel_mins = [0, 1, 1]
    channel_maxes = [255, 255, 255]

class YCrCbFilter(_ColorspaceFilter):
    channel_names = ["Y", "Cr", "Cb"]
    channel_mins = [0, 0, 0]
    channel_maxes = [255, 255, 255]


class XYZFilter(_ColorspaceFilter):
    channel_names = ["X", "Y", "Z"]
    channel_mins = [0, 0, 0]
    channel_maxes = [255, 255, 255]


class GrayscaleFilter(_ColorspaceFilter):
    channel_names = ["L"]
    channel_mins = [0]
    channel_maxes = [255]