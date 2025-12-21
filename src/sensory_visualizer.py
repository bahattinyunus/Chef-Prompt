import time
import sys
import random

def cinematic_print(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def show_sensory_map():
    layers = [
        "   [ NEURAL FLAVOR MAP v6.0 ]   ",
        "--------------------------------",
        "   Aroma: [####......] 42%      ",
        "   Texture: [#######...] 71%    ",
        "   Complexity: [#########.] 93% ",
        "--------------------------------"
    ]
    
    colors = ["\033[94m", "\033[93m", "\033[92m", "\033[91m"]
    reset = "\033[0m"

    print("\n" + colors[0] + "🔍 INITIALIZING MULTISENSORY SCAN..." + reset)
    time.sleep(0.5)
    
    ascii_art = r"""
       .---.
      /     \
     | () () |  <- [MOLECULAR NODE]
      \  ^  /
       |||||
       |||||    <- [UMAMI RECEPTORS]
    """
    
    for line in ascii_art.split('\n'):
        cinematic_print(colors[1] + line + reset, 0.005)
        
    for layer in layers:
        cinematic_print(colors[2] + layer + reset, 0.02)
        
    print("\n" + colors[3] + "✅ ANALYSIS COMPLETE: AESTHETIC MASTERPIECE DETECTED." + reset)

if __name__ == "__main__":
    try:
        show_sensory_map()
    except KeyboardInterrupt:
        print("\nScan Aborted.")
