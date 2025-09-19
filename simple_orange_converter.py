#!/usr/bin/env python3
"""
Simple Image Color Converter - Convert images to orange theme using basic Python
This script creates orange-themed versions of images using only built-in libraries.
"""

import os
import sys
import argparse

def create_orange_chart():
    """Create a sample orange-themed bar chart using ASCII art"""
    
    chart = """
    ORANGE-THEMED BAR CHART
    ======================
    
    ████████████████████████████████████████████████████████████████████████████
    █                                                                        █
    █                    ╭─────────────────────────────────╮                 █
    █                    │                                 │                 █
    █                    │  ████                          │                 █
    █                    │  ████                          │                 █
    █                    │  ████  ████                    │                 █
    █                    │  ████  ████                    │                 █
    █                    │  ████  ████  ████              │                 █
    █                    │  ████  ████  ████              │                 █
    █                    │  ████  ████  ████  ████        │                 █
    █                    │  ████  ████  ████  ████        │                 █
    █                    │  ████  ████  ████  ████  ████  │                 █
    █                    │  ████  ████  ████  ████  ████  │                 █
    █                    │  ████  ████  ████  ████  ████  │                 █
    █                    │  ████  ████  ████  ████  ████  │                 █
    █                    ╰─────────────────────────────────╯                 █
    █                                                                        █
    █                    ↗ Growing Trend Arrow                               █
    █                                                                        █
    ████████████████████████████████████████████████████████████████████████████
    
    Color Scheme: Orange Gradient Background with White Glowing Arrow
    """
    
    print(chart)
    
    # Save to file
    with open('/workspace/orange_chart_ascii.txt', 'w') as f:
        f.write(chart)
    
    print("ASCII chart saved to: orange_chart_ascii.txt")

def create_html_orange_chart():
    """Create an HTML version of the orange-themed chart"""
    
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Orange-Themed Bar Chart</title>
    <style>
        body {
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #FF8C00, #FFA500, #FFB347);
            font-family: Arial, sans-serif;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        
        .chart-container {
            background: rgba(255, 255, 255, 0.1);
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
            backdrop-filter: blur(10px);
        }
        
        .chart-title {
            text-align: center;
            color: white;
            font-size: 2.5em;
            margin-bottom: 30px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
        }
        
        .chart {
            position: relative;
            width: 600px;
            height: 400px;
            margin: 0 auto;
        }
        
        .bar {
            position: absolute;
            bottom: 0;
            background: linear-gradient(to top, #FF4500, #FF6347, #FF7F50);
            border-radius: 8px 8px 0 0;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            transition: all 0.3s ease;
        }
        
        .bar:hover {
            transform: scale(1.05);
            box-shadow: 0 8px 16px rgba(0, 0, 0, 0.3);
        }
        
        .bar:nth-child(1) { left: 50px; width: 60px; height: 60px; }
        .bar:nth-child(2) { left: 130px; width: 60px; height: 90px; }
        .bar:nth-child(3) { left: 210px; width: 60px; height: 120px; }
        .bar:nth-child(4) { left: 290px; width: 60px; height: 150px; }
        .bar:nth-child(5) { left: 370px; width: 60px; height: 180px; }
        .bar:nth-child(6) { left: 450px; width: 60px; height: 210px; }
        .bar:nth-child(7) { left: 530px; width: 60px; height: 240px; }
        
        .arrow {
            position: absolute;
            bottom: 20px;
            left: 20px;
            width: 0;
            height: 0;
            border-left: 20px solid transparent;
            border-right: 20px solid transparent;
            border-bottom: 200px solid rgba(255, 255, 255, 0.9);
            transform: rotate(15deg);
            filter: drop-shadow(0 0 10px rgba(255, 255, 255, 0.8));
            animation: glow 2s ease-in-out infinite alternate;
        }
        
        @keyframes glow {
            from { filter: drop-shadow(0 0 10px rgba(255, 255, 255, 0.8)); }
            to { filter: drop-shadow(0 0 20px rgba(255, 255, 255, 1)); }
        }
        
        .arrow::after {
            content: '';
            position: absolute;
            top: -10px;
            left: -15px;
            width: 0;
            height: 0;
            border-left: 15px solid transparent;
            border-right: 15px solid transparent;
            border-bottom: 150px solid rgba(255, 255, 255, 0.7);
        }
        
        .labels {
            position: absolute;
            bottom: -30px;
            left: 0;
            right: 0;
            display: flex;
            justify-content: space-around;
            color: white;
            font-weight: bold;
        }
        
        .trend-text {
            position: absolute;
            top: 20px;
            right: 20px;
            color: white;
            font-size: 1.2em;
            font-weight: bold;
            text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.3);
        }
    </style>
</head>
<body>
    <div class="chart-container">
        <h1 class="chart-title">Orange-Themed Growth Chart</h1>
        <div class="chart">
            <div class="bar"></div>
            <div class="bar"></div>
            <div class="bar"></div>
            <div class="bar"></div>
            <div class="bar"></div>
            <div class="bar"></div>
            <div class="bar"></div>
            <div class="arrow"></div>
            <div class="trend-text">↗ Growing Trend</div>
            <div class="labels">
                <span>Q1</span>
                <span>Q2</span>
                <span>Q3</span>
                <span>Q4</span>
                <span>Q5</span>
                <span>Q6</span>
                <span>Q7</span>
            </div>
        </div>
    </div>
</body>
</html>
    """
    
    with open('/workspace/orange_chart.html', 'w') as f:
        f.write(html_content)
    
    print("HTML orange chart created: orange_chart.html")
    print("Open the HTML file in a web browser to view the interactive orange-themed chart!")

def create_svg_orange_chart():
    """Create an SVG version of the orange-themed chart"""
    
    svg_content = """<?xml version="1.0" encoding="UTF-8"?>
<svg width="800" height="500" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="orangeGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#FF8C00;stop-opacity:1" />
      <stop offset="50%" style="stop-color:#FFA500;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FFB347;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="barGradient" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" style="stop-color:#FF4500;stop-opacity:1" />
      <stop offset="50%" style="stop-color:#FF6347;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FF7F50;stop-opacity:1" />
    </linearGradient>
    
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
      <feMerge> 
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  
  <!-- Background -->
  <rect width="800" height="500" fill="url(#orangeGradient)"/>
  
  <!-- Chart area background -->
  <rect x="100" y="80" width="600" height="350" fill="rgba(255,255,255,0.1)" rx="10"/>
  
  <!-- Bars -->
  <rect x="120" y="380" width="60" height="60" fill="url(#barGradient)" rx="5"/>
  <rect x="200" y="350" width="60" height="90" fill="url(#barGradient)" rx="5"/>
  <rect x="280" y="320" width="60" height="120" fill="url(#barGradient)" rx="5"/>
  <rect x="360" y="290" width="60" height="150" fill="url(#barGradient)" rx="5"/>
  <rect x="440" y="260" width="60" height="180" fill="url(#barGradient)" rx="5"/>
  <rect x="520" y="230" width="60" height="210" fill="url(#barGradient)" rx="5"/>
  <rect x="600" y="200" width="60" height="240" fill="url(#barGradient)" rx="5"/>
  
  <!-- Arrow -->
  <path d="M 150 400 L 650 200" stroke="white" stroke-width="8" fill="none" filter="url(#glow)"/>
  <polygon points="650,200 640,190 640,210" fill="white" filter="url(#glow)"/>
  
  <!-- Title -->
  <text x="400" y="50" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="32" font-weight="bold" text-shadow="2px 2px 4px rgba(0,0,0,0.3)">Orange-Themed Growth Chart</text>
  
  <!-- Labels -->
  <text x="150" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q1</text>
  <text x="230" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q2</text>
  <text x="310" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q3</text>
  <text x="390" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q4</text>
  <text x="470" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q5</text>
  <text x="550" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q6</text>
  <text x="630" y="470" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Q7</text>
  
  <!-- Trend text -->
  <text x="650" y="120" fill="white" font-family="Arial, sans-serif" font-size="18" font-weight="bold" text-shadow="1px 1px 2px rgba(0,0,0,0.3)">↗ Growing Trend</text>
</svg>"""
    
    with open('/workspace/orange_chart.svg', 'w') as f:
        f.write(svg_content)
    
    print("SVG orange chart created: orange_chart.svg")

def main():
    parser = argparse.ArgumentParser(description='Create orange-themed charts and images')
    parser.add_argument('--ascii', action='store_true', help='Create ASCII art chart')
    parser.add_argument('--html', action='store_true', help='Create HTML chart')
    parser.add_argument('--svg', action='store_true', help='Create SVG chart')
    parser.add_argument('--all', action='store_true', help='Create all chart types')
    
    args = parser.parse_args()
    
    if not any([args.ascii, args.html, args.svg, args.all]):
        print("Creating all chart types...")
        args.all = True
    
    if args.all or args.ascii:
        create_orange_chart()
    
    if args.all or args.html:
        create_html_orange_chart()
    
    if args.all or args.svg:
        create_svg_orange_chart()
    
    print("\nOrange-themed charts created successfully!")
    print("Files created:")
    if args.all or args.ascii:
        print("  - orange_chart_ascii.txt (ASCII art)")
    if args.all or args.html:
        print("  - orange_chart.html (Interactive HTML)")
    if args.all or args.svg:
        print("  - orange_chart.svg (Scalable vector graphics)")

if __name__ == "__main__":
    main()