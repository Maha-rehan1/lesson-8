import cv2
import matplotlib.pyplot as plt
image = cv2.imread('im.jpeg')
imagergb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(imagergb)
plt.title('image')
plt.show()

gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray, cmap='gray')
plt.title("Gray Image")
plt.show()

cropped = image[110:170,0:70]
croppedrgb = cv2.cvtColor(cropped,cv2.COLOR_BGR2RGB)
plt.imshow(croppedrgb)
plt.title("Cropped Region")
plt.show()

