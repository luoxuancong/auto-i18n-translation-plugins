#!/usr/bin/env python3
"""
Image Color Scheme Converter - Convert images to orange theme
This script converts images from their current color scheme to an orange theme.
"""

import cv2
import numpy as np
from PIL import Image, ImageEnhance
import argparse
import os
import sys

def convert_to_orange_theme(image_path, output_path=None):
    """
    Convert an image to orange color scheme
    
    Args:
        image_path (str): Path to input image
        output_path (str): Path to save output image (optional)
    
    Returns:
        PIL.Image: Converted image
    """
    try:
        # Load image
        img = Image.open(image_path)
        
        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Convert to numpy array for processing
        img_array = np.array(img)
        
        # Method 1: Color mapping - convert blues to oranges
        orange_img = blue_to_orange_mapping(img_array)
        
        # Method 2: Hue shifting - shift colors towards orange
        orange_img_hue = hue_shift_to_orange(img_array)
        
        # Method 3: Selective color replacement
        orange_img_selective = selective_color_replacement(img_array)
        
        # Combine methods for best result
        final_img = combine_methods(img_array, orange_img, orange_img_hue, orange_img_selective)
        
        # Convert back to PIL Image
        result_img = Image.fromarray(final_img.astype(np.uint8))
        
        # Save if output path provided
        if output_path:
            result_img.save(output_path)
            print(f"Orange-themed image saved to: {output_path}")
        
        return result_img
        
    except Exception as e:
        print(f"Error processing image: {e}")
        return None

def blue_to_orange_mapping(img_array):
    """Convert blue tones to orange tones"""
    result = img_array.copy()
    
    # Define blue color ranges
    blue_mask = (img_array[:, :, 2] > img_array[:, :, 0]) & (img_array[:, :, 2] > img_array[:, :, 1])
    
    # Convert blue pixels to orange
    result[blue_mask] = [
        np.minimum(255, img_array[blue_mask, 0] * 1.5),  # Increase red
        img_array[blue_mask, 1] * 0.8,                   # Decrease green slightly
        img_array[blue_mask, 2] * 0.3                    # Decrease blue significantly
    ]
    
    return result

def hue_shift_to_orange(img_array):
    """Shift hue towards orange range"""
    # Convert to HSV
    hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
    
    # Orange hue is around 20-30 degrees
    # Shift blue hues (around 120 degrees) towards orange
    blue_mask = (hsv[:, :, 0] > 100) & (hsv[:, :, 0] < 140)
    hsv[blue_mask, 0] = 25  # Orange hue
    
    # Increase saturation for more vibrant orange
    hsv[blue_mask, 1] = np.minimum(255, hsv[blue_mask, 1] * 1.2)
    
    # Convert back to RGB
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

def selective_color_replacement(img_array):
    """Selective color replacement for specific color ranges"""
    result = img_array.copy()
    
    # Create mask for blue-ish colors
    blue_mask = create_blue_mask(img_array)
    
    # Replace with orange gradient
    orange_gradient = create_orange_gradient(img_array.shape[:2])
    
    # Apply replacement
    result[blue_mask] = orange_gradient[blue_mask]
    
    return result

def create_blue_mask(img_array):
    """Create mask for blue-ish colors"""
    # Convert to HSV for better color detection
    hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
    
    # Define blue color range in HSV
    lower_blue = np.array([100, 50, 50])
    upper_blue = np.array([140, 255, 255])
    
    # Create mask
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
    return mask > 0

def create_orange_gradient(shape):
    """Create orange gradient matching image shape"""
    height, width = shape
    
    # Create gradient from dark orange to light orange
    gradient = np.zeros((height, width, 3), dtype=np.uint8)
    
    for y in range(height):
        for x in range(width):
            # Create gradient effect
            intensity = (x / width) * 0.7 + 0.3
            
            # Orange colors (RGB)
            gradient[y, x] = [
                int(255 * intensity),           # Red
                int(165 * intensity),          # Green (orange component)
                int(0 * intensity)              # Blue
            ]
    
    return gradient

def combine_methods(original, method1, method2, method3):
    """Combine different conversion methods for best result"""
    # Weighted combination
    result = (original * 0.1 + method1 * 0.4 + method2 * 0.3 + method3 * 0.2)
    return np.clip(result, 0, 255)

def create_sample_chart():
    """Create a sample bar chart with orange theme"""
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    
    # Create figure with orange theme
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Orange gradient background
    gradient = np.linspace(0.8, 0.4, 100).reshape(100, 1)
    gradient = np.hstack([gradient, gradient * 0.6, gradient * 0.2])
    
    ax.imshow(gradient, extent=[0, 7, 0, 8], aspect='auto', alpha=0.8)
    
    # Create bars with orange gradient
    bars_data = [1, 2, 3, 4, 5, 6, 7]
    colors = ['#FF8C00', '#FF7F00', '#FF6B00', '#FF5500', '#FF4500', '#FF3500', '#FF2500']
    
    bars = ax.bar(range(7), bars_data, color=colors, alpha=0.8, edgecolor='white', linewidth=2)
    
    # Add gradient effect to bars
    for i, bar in enumerate(bars):
        # Create gradient effect
        gradient_color = plt.cm.Oranges(0.3 + i * 0.1)
        bar.set_color(gradient_color)
    
    # Add arrow
    arrow = patches.FancyArrowPatch((0.5, 1), (6.5, 7), 
                                   arrowstyle='->', mutation_scale=30, 
                                   color='white', linewidth=4, alpha=0.9)
    ax.add_patch(arrow)
    
    # Add glow effect to arrow
    arrow_glow = patches.FancyArrowPatch((0.5, 1), (6.5, 7), 
                                        arrowstyle='->', mutation_scale=35, 
                                        color='white', linewidth=8, alpha=0.3)
    ax.add_patch(arrow_glow)
    
    # Customize appearance
    ax.set_xlim(-0.5, 6.5)
    ax.set_ylim(0, 8)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)
    
    # Set background color
    fig.patch.set_facecolor('#FFE4B5')
    ax.set_facecolor('#FFE4B5')
    
    plt.tight_layout()
    plt.savefig('/workspace/orange_chart_sample.png', dpi=300, bbox_inches='tight', 
                facecolor='#FFE4B5', edgecolor='none')
    plt.close()
    
    print("Sample orange-themed chart created: orange_chart_sample.png")

def main():
    parser = argparse.ArgumentParser(description='Convert images to orange color scheme')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('-o', '--output', help='Output image path')
    parser.add_argument('--sample', action='store_true', help='Create sample orange chart')
    
    args = parser.parse_args()
    
    if args.sample:
        create_sample_chart()
        return
    
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found")
        return
    
    # Generate output filename if not provided
    if not args.output:
        name, ext = os.path.splitext(args.input)
        args.output = f"{name}_orange{ext}"
    
    # Process image
    result = convert_to_orange_theme(args.input, args.output)
    
    if result:
        print(f"Successfully converted image to orange theme!")
        print(f"Input: {args.input}")
        print(f"Output: {args.output}")
    else:
        print("Failed to convert image")

if __name__ == "__main__":
    main()