import os
import sys
import time
import math
import random
import shutil
import argparse

# Enable ANSI escape sequences on Windows
if sys.platform == "win32":
    os.system("")  # Activates VT100 processing
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

# ANSI Escape Sequences
CLEAR = "\033[2J"
HOME = "\033[H"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
RESET = "\033[0m"

# HSL-like ANSI 24-bit True Color utility
def rgb_color(r, g, b):
    return f"\033[38;2;{int(r)};{int(g)};{int(b)}m"

def hsv_to_rgb(h, s, v):
    """h: 0-360, s: 0-1, v: 0-1"""
    c = v * s
    x = c * (1 - abs((h / 60.0) % 2 - 1))
    m = v - c
    if 0 <= h < 60:
        r, g, b = c, x, 0
    elif 60 <= h < 120:
        r, g, b = x, c, 0
    elif 120 <= h < 180:
        r, g, b = 0, c, x
    elif 180 <= h < 240:
        r, g, b = 0, x, c
    elif 240 <= h < 300:
        r, g, b = x, 0, c
    else:
        r, g, b = c, 0, x
    return int((r + m) * 255), int((g + m) * 255), int((b + m) * 255)

class SineWave:
    def __init__(self):
        self.phase = 0.0

    def draw(self, width, height):
        output = []
        mid_y = height // 2
        for y in range(height):
            line = []
            for x in range(width):
                # Calculate double wave interference
                val1 = math.sin(x * 0.1 + self.phase)
                val2 = math.cos(x * 0.05 - self.phase * 0.5)
                val = (val1 + val2) / 2.0
                target_y = int(mid_y + val * (height // 3))
                
                if y == target_y:
                    # Dynamically calculate hue based on X and phase for premium gradients
                    hue = (x * (360 / width) + self.phase * 20) % 360
                    r, g, b = hsv_to_rgb(hue, 1.0, 1.0)
                    line.append(rgb_color(r, g, b) + "█")
                else:
                    line.append(" ")
            output.append("".join(line))
        self.phase += 0.15
        return "\n".join(output)

class MatrixRain:
    def __init__(self, width):
        self.width = width
        self.drops = [random.randint(-20, 0) for _ in range(width)]
        self.speeds = [random.uniform(0.5, 1.5) for _ in range(width)]
        self.chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%"

    def draw(self, width, height):
        # Handle resize
        if len(self.drops) < width:
            self.drops.extend([random.randint(-20, 0) for _ in range(width - len(self.drops))])
            self.speeds.extend([random.uniform(0.5, 1.5) for _ in range(width - len(self.speeds))])

        grid = [[" " for _ in range(width)] for _ in range(height)]
        
        for x in range(min(width, len(self.drops))):
            curr_y = int(self.drops[x])
            for i in range(12):  # Length of tail
                y = curr_y - i
                if 0 <= y < height:
                    # Color fade: white tip, green fading tail
                    if i == 0:
                        grid[y][x] = rgb_color(255, 255, 255) + random.choice(self.chars)
                    else:
                        green_val = max(50, 255 - (i * 20))
                        grid[y][x] = rgb_color(0, green_val, 0) + random.choice(self.chars)
            
            # Update position
            self.drops[x] += self.speeds[x]
            if self.drops[x] - 12 > height:
                self.drops[x] = random.randint(-10, 0)
                self.speeds[x] = random.uniform(0.5, 1.5)
                
        output = [RESET + "".join(row) for row in grid]
        return "\n".join(output)

class ParticleFountain:
    def __init__(self):
        self.particles = []

    def draw(self, width, height):
        # Launch new particles
        if len(self.particles) < 40:
            for _ in range(3):
                self.particles.append({
                    "x": width // 2,
                    "y": height - 2,
                    "vx": random.uniform(-1.5, 1.5),
                    "vy": random.uniform(-2.5, -1.0),
                    "char": random.choice("*+.oO#@"),
                    "age": 0,
                    "max_age": random.randint(20, 45)
                })

        grid = [[" " for _ in range(width)] for _ in range(height)]
        active = []
        
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.1  # Gravity
            p["age"] += 1
            
            px, py = int(p["x"]), int(p["y"])
            if 0 <= px < width and 0 <= py < height and p["age"] < p["max_age"]:
                # Color transitions: Hot Yellow/Magenta down to cool Blue/Indigo
                ratio = p["age"] / p["max_age"]
                hue = (60 - ratio * 180) % 360  # Shift Yellow (60) to Cyan/Blue
                r, g, b = hsv_to_rgb(hue, 1.0, 1.0)
                grid[py][px] = rgb_color(r, g, b) + p["char"]
                active.append(p)
                
        self.particles = active
        output = [RESET + "".join(row) for row in grid]
        return "\n".join(output)

class TextPulse:
    def __init__(self, text="SOBERMIND LABS"):
        self.text = text
        self.phase = 0.0

    def draw(self, width, height):
        output = []
        mid_y = height // 2
        text_len = len(self.text)
        start_x = max(0, (width - text_len) // 2)
        
        # Frequency waves for glow background effect
        for y in range(height):
            line = []
            for x in range(width):
                if y == mid_y and start_x <= x < start_x + text_len:
                    char_idx = x - start_x
                    char = self.text[char_idx]
                    # Compute pulse color
                    hue = (self.phase * 50 + char_idx * 15) % 360
                    r, g, b = hsv_to_rgb(hue, 0.9, 1.0)
                    line.append(rgb_color(r, g, b) + "\033[1m" + char + RESET)
                else:
                    # Wave patterns in background
                    dist = math.sqrt((x - width//2)**2 + (y - height//2)**2)
                    bg_val = math.sin(dist * 0.15 - self.phase)
                    if bg_val > 0.8:
                        r, g, b = hsv_to_rgb((self.phase * 10) % 360, 0.7, 0.15)
                        line.append(rgb_color(r, g, b) + "." + RESET)
                    else:
                        line.append(" ")
            output.append("".join(line))
        self.phase += 0.08
        return "\n".join(output)

def run_demo(animation_name, duration=10.0):
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.write(CLEAR)
    sys.stdout.flush()
    
    start_time = time.time()
    
    # Instantiate animation
    size = shutil.get_terminal_size()
    width, height = size.columns, size.lines - 1
    
    if animation_name == "sine":
        engine = SineWave()
    elif animation_name == "matrix":
        engine = MatrixRain(width)
    elif animation_name == "fountain":
        engine = ParticleFountain()
    elif animation_name == "pulse":
        engine = TextPulse()
    else:
        engine = SineWave()
        
    try:
        while True:
            # Check terminal size
            size = shutil.get_terminal_size()
            w, h = size.columns, size.lines - 1
            
            frame = engine.draw(w, h)
            
            # Print frame
            sys.stdout.write(HOME + frame)
            sys.stdout.flush()
            time.sleep(0.04)  # ~25 FPS
            
            if duration and (time.time() - start_time) > duration:
                break
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.write(RESET)
        sys.stdout.write(CLEAR)
        sys.stdout.write(HOME)
        sys.stdout.flush()

def main():
    parser = argparse.ArgumentParser(description="TermAnimate: Beautiful mathematical terminal animation engine")
    parser.add_argument("--demo", choices=["sine", "matrix", "fountain", "pulse"], default="sine",
                        help="Select which animation demo to run")
    parser.add_argument("--duration", type=float, default=0.0,
                        help="Duration to run the animation in seconds (0 for infinite)")
    args = parser.parse_args()
    
    print(f"Starting {args.demo} animation. Press Ctrl+C to exit.")
    time.sleep(1.0)
    run_demo(args.demo, args.duration)

if __name__ == "__main__":
    main()
