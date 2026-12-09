import sys
from termcolor import colored, cprint
from termcolor import bold, italic, on_blue, red, reset, blue

text = colored("Hello, World!", "red", attrs=["reverse", "blink"])
print(text)
cprint("Hello, World!", "green", "on_red")

print_red_on_cyan = lambda x: cprint(x, "red", "on_cyan")
print_red_on_cyan("Hello, World!")
print_red_on_cyan("Hello, Universe!")

for i in range(10):
    cprint(i, "magenta", end=" ")

cprint("Attention!", "red", attrs=["bold"], file=sys.stderr)

# You can also specify 0-255 RGB ints via a tuple
cprint("Both foreground and background can use tuples", (100, 150, 250), (50, 60, 70))

# colored(문자열, 글자색, 배경색, attrs=[스타일])
result = colored("Hello", "light_magenta", "on_light_blue", ["bold", "italic"])
print(result)

print(f"{red}{on_blue}Hello{reset} {italic}World{reset}")
print(bold(red("Hello")) + " " + italic("World"))
print(bold(f"{red('Hello')}, World!"))  # still bold after the red
print(red(f"Error in {blue('config.toml')}: not found"))  # ": not found" is not red