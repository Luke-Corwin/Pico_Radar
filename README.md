# Pico Radar Scanner

A Raspberry Pi Pico-based radar system using a servo-mounted ultrasonic sensor to scan distances and send real-time data to a laptop for visualization. Now expanded with a PIR motion sensor, OLED display, LED indicators, and an active buzzer for local alerts.

## Overview

The servo sweeps an HC-SR04 ultrasonic sensor across an angle range while measuring distance at each step. The Pico sends angle and distance data over USB serial for live radar visualization on a laptop. A PIR sensor watches the full field of view independently of the sweep, and an OLED display shows live distance and motion status directly on the device.

## Features

- Real-time distance scanning with servo sweep
- USB serial output feeding a live laptop radar visualization
- HC-SR501 PIR sensor for full-coverage passive motion detection
- SSD1306 OLED display showing distance, angle, and motion alerts
- Red/green LED indicators — green = clear, red = detected
- Active buzzer beep on detection
- `radar.py` auto-retries serial connection — just run it and plug in the Pico

## Hardware

- Raspberry Pi Pico
- HC-SR04 ultrasonic sensor (with voltage divider on Echo pin)
- SG90 servo motor
- HC-SR501 PIR sensor
- SSD1306 0.96" OLED display (I2C)
- Active buzzer
- Red LED + 220Ω resistor
- Green LED + 220Ω resistor
- Breadboard and jumper wires

## Wiring

| Component      | Pin/Signal | Pico GPIO  |
|----------------|------------|------------|
| Servo          | Signal     | GP15       |
| Servo          | Power      | VBUS (5V)  |
| HC-SR04        | Trig       | GP3        |
| HC-SR04        | Echo       | GP2 (÷2 voltage divider) |
| HC-SR04        | VCC        | VBUS (5V)  |
| OLED           | SDA        | GP4        |
| OLED           | SCL        | GP5        |
| OLED           | VCC        | 3.3V       |
| PIR            | OUT        | GP16       |
| PIR            | VCC        | VBUS (5V)  |
| Green LED      | Anode      | GP12 (220Ω)|
| Red LED        | Anode      | GP13 (220Ω)|
| Buzzer         | +          | GP14       |

## Project Structure

- `main.py` – Pico firmware: sweep, ultrasonic, PIR, OLED, LEDs, buzzer
- `radar.py` – Laptop visualization script (pygame)
- `images/` – Photos and setup screenshots
- `videos/` – Demo recordings

## How It Works

The Pico sweeps the servo from 0° to 180° and back, firing the ultrasonic sensor at each step. Readings are sent as `angle,distance` over USB serial. If an object is within range or the PIR detects motion, the red LED lights, the buzzer beeps, and the OLED shows the distance and a motion alert. The laptop runs `radar.py` to render a live radar display from the serial data.

## Usage

1. Copy `main.py` and `ssd1306.py` to the Pico using Thonny
2. Disconnect/close Thonny
3. Run `radar.py` on your laptop — it will wait until the Pico connects
4. Replug the Pico — it auto-runs `main.py` on boot and the radar display starts

## Dependencies

- `ssd1306.py` must be on the Pico ([download here](https://github.com/micropython/micropython-lib/blob/master/micropython/drivers/display/ssd1306/ssd1306.py))
- Laptop: `pygame`, `pyserial` (`pip install pygame pyserial`)

## Notes

- PIR sensor needs ~30 seconds warmup after power-on for full sensitivity
- If the servo jitters, adjust `SERVO_MIN` / `SERVO_MAX` in `main.py`
- Detection range is set to 80cm by default — change `MAX_DIST` in `main.py`
