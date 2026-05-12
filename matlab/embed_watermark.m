image = imread('images/host_image.jpg');
image_gray = rgb2gray(image);

F = fft2(double(image_gray));
Fshift = fftshift(F);

watermark = zeros(size(image_gray));
watermark = insertText(watermark, [50 100], 'WATERMARK', 'FontSize', 30, 'BoxOpacity', 0);
watermark = rgb2gray(watermark);

[rows, cols] = size(image_gray);
crow = round(rows/2); ccol = round(cols/2);
Fshift(crow-30:crow+30, ccol-30:ccol+30) = ...
    Fshift(crow-30:crow+30, ccol-30:ccol+30) + watermark(crow-30:crow+30, ccol-30:ccol+30);

img_back = abs(ifft2(ifftshift(Fshift)));
imwrite(uint8(img_back), 'images/watermarked.jpg');
imshow(img_back, []), title('Watermarked');
