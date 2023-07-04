# 1/21/23
# Kimberly Wang
# DeCoDe UROP
# IAP 2023

import cv2
import os.path

NUM_OF_BIKES = 4800


def is_empty_img(img):
    for x in range(img.shape[0]):
        for y in range(img.shape[1]):
            red, blue, green = img[x,y]
            if red != 255 or blue != 255 or green != 255:
                return False
    return True

invalid_bikes = []
invalid = 0
components = ["frame", "handlebar", "saddle", "wheel"]
base_file = "BIKED Dataset 2/Images/"
file = open("invalid_bikes.txt", 'w')

file.write("Invalid bikes information. "  + str(NUM_OF_BIKES) + " bikes tested.\n")
file.write("{:<10} {:<10} {:<10} {:<10} {:<10} \n".format("number", *components))

for bike in range(1, NUM_OF_BIKES + 1):
    print(bike)
    bike_rep = [bike]
    valid_bike = True
    for component in components:
        valid_component = True
        filename = base_file + component + "_" + str(bike) + ".png"
        if not os.path.isfile(filename) or is_empty_img(cv2.imread(filename)):
            valid_component = False
        
        bike_rep.append(valid_component)
        valid_bike &= valid_component
        if not valid_component:
            break
        
    if not valid_bike:
        invalid += 1
        zeroes = ["_"] * (5 - len(bike_rep))
        file.write("{:<10} {:<10} {:<10} {:<10} {:<10} \n".format(*bike_rep, *zeroes))

file.write("\nNumber of invalid bikes: " + str(invalid) + " (out of " + str(NUM_OF_BIKES) + " bikes)")
file.close()
print("File completed.")
