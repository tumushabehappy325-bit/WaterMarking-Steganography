import cv2, numpy as np, matplotlib.pyplot as plt

image = cv2.imread('images/host_image.jpg', cv2.IMREAD_GRAYSCALE)
f = np.fft.fft2(image); fshift = np.fft.fftshift(f)

watermark = np.zeros_like(image)
cv2.putText(watermark, 'WATERMARK', (50,100), cv2.FONT_HERSHEY_SIMPLEX, 2, (255), 5)

rows, cols = image.shape; crow, ccol = rows//2, cols//2
fshift[crow-30:crow+30, ccol-30:ccol+30] += watermark[crow-30:crow+30, ccol-30:ccol+30]

img_back = np.fft.ifft2(np.fft.ifftshift(fshift))
img_back = np.abs(img_back)

cv2.imwrite('images/watermarked.jpg', img_back)
plt.imshow(img_back, cmap='gray'); plt.title('Watermarked'); plt.show()
