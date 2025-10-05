#filled rectangle
import cv2

image=cv2.imread("pikachu.png")

start_point=(10,10)

end_point=(300,300)

color=(234,17,123)

width=-1

image_with_filled_rectangle=cv2.rectangle(image,start_point,end_point,color,width)

cv2.imshow("image with a filled rectangle",image_with_filled_rectangle)

cv2.waitKey(0)

cv2.destroyAllWindows()