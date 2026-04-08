import random
import sys

from generator import MazeGenerator
from renderer import render, animate, clear, build_path_coords
from parsing import get_config

COLORS = [
    "\033[92m", "\033[91m", "\033[93m",
    "\033[94m", "\033[95m", "\033[96m", "\033[97m"
]


def run(config_path: str):
    try:
        config = get_config(config_path)

        width = config["WIDTH"]
        height = config["HEIGHT"]
        entry = config["ENTRY"]
        exit_ = config["EXIT"]
        perfect = config["PERFECT"]
        seed = config["SEED"]
        output_file = config["OUTPUT_FILE"]

        # 🔥 IMPORTANT: if seed is None → true randomness each run
        current_seed = seed if seed is not None else random.randint(0, 10**9)

        gen = MazeGenerator(width, height, entry, exit_, perfect, current_seed)
        gen.generate()
        gen.write_to_file(output_file)  # ✅ REQUIRED

        color_index = 0
        show_path = True
        show_pattern = True

        while True:
            clear()
            path = build_path_coords(gen) if show_path else []
            render(gen, path, COLORS[color_index], show_pattern)

            print("\n1. Regenerate")
            print("2. Change color")
            print("3. Toggle path")
            print("4. Animate")
            print("5. Toggle 42 pattern")
            print("6. Quit")

            c = input("choice: ").strip()

            if c == "1":
                # 🔥 Correct regeneration logic
                if seed is None:
                    current_seed = random.randint(0, 10**9)
                else:
                    current_seed = random.randint(0, 10**9)

                gen = MazeGenerator(width, height, entry, exit_, perfect, current_seed)
                gen.generate()
                gen.write_to_file(output_file)  # ✅ REQUIRED

            elif c == "2":
                color_index = (color_index + 1) % len(COLORS)

            elif c == "3":
                show_path = not show_path

            elif c == "4":
                animate(gen, COLORS[color_index], show_pattern)

            elif c == "5":
                show_pattern = not show_pattern

            elif c == "6":
                break

            else:
                print("Invalid choice.")

    except (ValueError, FileNotFoundError, PermissionError) as e:
        print(f"\nConfiguration/Error: {e}")
    except KeyboardInterrupt:
        print("\nInterrupted.")
    except EOFError:
        print("\nInput closed.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <config_file>")
        sys.exit(1)

    run(sys.argv[1])
