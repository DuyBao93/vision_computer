from . import *
import cv2 as cv
import argparse

choices = {
    "bgr": BGRFilter,
    "hsv": HSVFilter,
    "hls": HLSFilter,
    "lab": LabFilter,
    "luv": LuvFilter,
    "ycc": YCrCbFilter,
    "xyz": XYZFilter,
    "gray": GrayscaleFilter,
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        "test color thresholding of images in different colorspaces"
    )
    parser.add_argument(
        "colorspace", choices=list(choices.keys()), help="colorspace to filter in"
    )
    args = parser.parse_args()