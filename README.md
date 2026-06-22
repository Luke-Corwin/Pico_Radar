# Pico Radar Scanner

A Raspberry Pi Pico-based radar system using a servo-mounted ultrasonic sensor to scan distances and send real-time data to a laptop for visualization.

## Overview

The servo sweeps an HC-SR04 ultrasonic sensor across an angle range while measuring distance at each step. The Pico sends the angle and distance data over USB serial, where it can be displayed as a live radar-style visualization on a computer.

This project is designed to be simple, modular, and easy to expand into more advanced sensor or robotics systems.

## Features

- Real-time distance scanning
- Servo-based angular sweep
- USB serial data output
- Laptop radar visualization support
- Modular test scripts for debugging hardware

## Hardware

- Raspberry Pi Pico  
- HC-SR04 ultrasonic sensor  
- SG90 servo motor  
- Breadboard and jumper wires  

## Project Structure

- `main.py` – Full radar scanning program  
- `radar.py` – Laptop visualization script  
- `test/` – Hardware test scripts (servo, ultrasonic, combined tests)  
- `images/` – Photos and setup screenshots  
- `videos/` – Demo recordings  

## How It Works

The Pico rotates the servo from 0° to 180° while taking distance readings from the ultrasonic sensor. Each reading is sent as `angle,distance` over serial USB. A Python program on the laptop reads this data and renders it as a live radar display.

## Future Improvements

Planned upgrades include better visualization, smoother scanning, OLED support, improved accuracy filtering, and possible wireless data transmission.

## Notes

Close Thonny before running the laptop visualization script to free the COM port.