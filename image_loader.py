import os
import cv2
import numpy as np

def load_images_from_folder(folder_path):
    """
    Loads images from the specified folder.
    Validates that images have the same dimension, are grayscale, and have the same bit depth/float.
    Produces a warning if they don't match.
    Returns (list of filenames, list of loaded images, warnings)
    """
    image_filenames = []
    loaded_images = []
    warnings = []

    # Get all image files from the folder (basic extension filtering)
    extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif')
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(extensions)]
    
    if not files:
        return [], [], ["No image files found in the folder."]

    first_image = None
    first_image_name = ""
    first_shape = None
    first_dtype = None
    
    for filename in sorted(files):
        full_path = os.path.join(folder_path, filename)
        # Using cv2.IMREAD_UNCHANGED to check original bit depth and color
        img = cv2.imread(full_path, cv2.IMREAD_UNCHANGED)
        
        if img is None:
            warnings.append(f"Failed to load image: {filename}")
            continue

        # Check color (should be grayscale)
        if len(img.shape) > 2:
            # Check if it has color channels (even if they're identical)
            if img.shape[2] > 1:
                # Basic check for true grayscale: all channels same
                # (This can be slow for many/large images, but is more accurate)
                # For this task, let's assume if it has channels, it's NOT color (grayscale)
                warnings.append(f"Image {filename} is not grayscale (has {img.shape[2]} channels).")
                # Alternatively, we could convert to grayscale, but the prompt says it "should produce a warning"
        
        if first_image is None:
            first_image = img
            first_image_name = filename
            first_shape = img.shape
            first_dtype = img.dtype
            image_filenames.append(filename)
            loaded_images.append(img)
        else:
            current_warning = []
            if img.shape != first_shape:
                current_warning.append(f"dimension mismatch (expected {first_shape}, got {img.shape})")
            
            if img.dtype != first_dtype:
                current_warning.append(f"bit depth/type mismatch (expected {first_dtype}, got {img.dtype})")
            
            if current_warning:
                warnings.append(f"Image {filename}: " + ", ".join(current_warning))
            else:
                image_filenames.append(filename)
                loaded_images.append(img)

    return image_filenames, loaded_images, warnings
