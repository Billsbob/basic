import os
import cv2
import numpy as np
from image_loader import load_images_from_folder

def create_test_images(folder):
    os.makedirs(folder, exist_ok=True)
    # 1. Base image: 100x100 grayscale, uint8
    img1 = np.zeros((100, 100), dtype=np.uint8)
    cv2.imwrite(os.path.join(folder, "img1.png"), img1)
    
    # 2. Matching image
    img2 = np.ones((100, 100), dtype=np.uint8) * 255
    cv2.imwrite(os.path.join(folder, "img2.png"), img2)
    
    # 3. Dimension mismatch
    img3 = np.zeros((100, 110), dtype=np.uint8)
    cv2.imwrite(os.path.join(folder, "img3_dim_mismatch.png"), img3)
    
    # 4. Bit depth mismatch (uint16)
    img4 = np.zeros((100, 100), dtype=np.uint16)
    cv2.imwrite(os.path.join(folder, "img4_depth_mismatch.tiff"), img4)
    
    # 5. Color image (3 channels)
    img5 = np.zeros((100, 100, 3), dtype=np.uint8)
    cv2.imwrite(os.path.join(folder, "img5_color_warning.png"), img5)

def test_loader():
    test_folder = "test_images"
    create_test_images(test_folder)
    
    filenames, images, warnings = load_images_from_folder(test_folder)
    
    print(f"Loaded filenames: {filenames}")
    print(f"Number of warnings: {len(warnings)}")
    for w in warnings:
        print(f"Warning: {w}")

    # Expected: 
    # img1.png, img2.png should load.
    # img3_dim_mismatch.png: warning about dimension.
    # img4_depth_mismatch.tiff: warning about bit depth.
    # img5_color_warning.png: warning about color.
    
    # Clean up
    for f in os.listdir(test_folder):
        os.remove(os.path.join(test_folder, f))
    os.rmdir(test_folder)

if __name__ == "__main__":
    test_loader()
