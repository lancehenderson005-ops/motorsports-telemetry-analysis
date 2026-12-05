# Assetto Corsa Telemetry Analysis Platform
A Python-based motorsports telemetry analysis platform built using MoTeC telemetry exports from Assetto Corsa.
## Features
### Telemetry Processing 
- Import MoTeC CSV telemetry exports
- Parse telemetry channels
- Single lap extraction
### Corner Detection
- Automatic braking zone detection
- Corner candidate generation
- Braking zone merging
### Driver Performance Metrics
- Minimum corner speed
- Peak brake pressure
- Apex detection
- Throttle reapplication detection
- Throttle delay calculation
### Analysis Tools
- Corner ranking 
- Driver coaching reports
- Session summaries
- Lap to Lap comparison
Fast lap analysis
## Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- MoTeC Telemetry
## Purpose
Build a telemetry analysis platform capable of identifying performance opportunities from motorsports telemetry and translating raw data into actionable racing insights.
## Screenshots

### Telemetry Overview
Plots/Milestones/telemetry_overview_lap9_v1.png
Single-lap telemetry visualization showing vehicle speed, throttle application, and brake inputs throughout a Watkins Glen Boot lap.

### Braking Zone Detection

Plots/Milestones/braking_zone_detection_v1.png
Automated braking zone detection algorithm identifying major braking events and corner candidates from telemetry data. 


## Example Output

### Driver Coaching Report
'''text Priority Corner: Corner 7
Throttle Delay: 71 m
Minimum Speed: 223 km/h
Peak Brake: 63%
Observation:
Throttle application occurs significantly later than the rest of the lap.
Recommendation:
Focus on earlier throttle application after the apex'''

### Lap Comparison
'''text 
Corner 3
Lap 4 Delay: 33 m
Lap 9 Delay: 2 m
Difference: -31 m
Findings:
Lap 9 achieved earlier throttle application and improved corner exit performance.'''