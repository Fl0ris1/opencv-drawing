#drawing a cricle

import cv2

image=cv2.imread("pikachu.png")

center_point=(300,300)

radius=100

color=(230,123,1)

width=-1

image_circle=cv2.circle(image,center_point,radius,color,width)

cv2.imshow("image with a circle", image_circle)

cv2.waitKey(0)

cv2.destroyAllWindows()