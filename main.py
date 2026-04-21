"""
Basic Lock Overlay Screen.
Developed by:
person6054 aka my discord

Works great when you set on windows scheduler idle.

Description:
This was simply a fun project I decided to make to make sure nobody in the house
would be able to get on my computer after I left it open, as you can use
windows schuduler to run an exe that plays this program when your
computer idles, which will cause all monitors to go black,
and require a quick login. Which I put as 1234.

It is a fairly basic program using tkinter for the windows, and stopping
quick tricks like alt f4, and no x to close the window, but it shouldn't
be used for any big security, since it is mainly for non tech people.
in a household
"""

import tkinter as tk
from screeninfo import get_monitors

# Constants
PASSWORD = "1234"  # (yeah im that guy)
WRONG_TEXT = "no getting in"
WINDOW_BG = "black"
TEXT_COLOR = "white"
ERROR_COLOR = "red"
FONT_MAIN = ("Arial", 22, "bold")
FONT_ENTRY = ("Arial", 18)

# App class
class LockOverlay:
    def __init__(self, root):
        self.root = root
        self.overlay_windows = []
        self.entry = None
        self.label = None
        self.password_var = tk.StringVar()

        self.root.title("Locked")
        self.root.configure(bg=WINDOW_BG)
        self.root.attributes("-topmost", True)
        self.root.protocol("WM_DELETE_WINDOW", self.disable_close)
        self.root.bind("<Alt-F4>", lambda event: "break")

        try:
            self.root.overrideredirect(True)
        except Exception:
            pass

        self.create_overlays()
        self.bind_keys()

    # Monitor Windows (incase we have more than one)
    def create_overlays(self):
        monitors = get_monitors()

        if not monitors:
            raise Exception("No monitors detected")

        primary_monitor = monitors[0]

        self.setup_window_on_monitor(self.root, primary_monitor, with_ui=True)
        self.overlay_windows.append(self.root)

        # The method to loop through all the monitors
        for monitor in monitors[1:]:
            black_window = tk.Toplevel(self.root)
            black_window.configure(bg=WINDOW_BG)
            black_window.attributes("-topmost", True)
            black_window.protocol("WM_DELETE_WINDOW", self.disable_close)

            # Stop them from escaping with Alt-F4
            black_window.bind("<Alt-F4>", lambda event: "break")

            try:
                black_window.overrideredirect(True)
            except Exception:
                pass

            self.setup_window_on_monitor(black_window, monitor, with_ui=False)
            self.overlay_windows.append(black_window)

    # Sets up the black screen for the window with scaled width and height.
    def setup_window_on_monitor(self, window, monitor, with_ui=False):
        geometry = f"{monitor.width}x{monitor.height}+{monitor.x}+{monitor.y}"
        window.geometry(geometry)

        if with_ui:
            main_frame = tk.Frame(window, bg=WINDOW_BG)
            main_frame.place(relx=0.5, rely=0.5, anchor="center")

            self.label = tk.Label(
                main_frame,
                text="Enter Password",
                fg=TEXT_COLOR,
                bg=WINDOW_BG,
                font=FONT_MAIN
            )
            self.label.pack(pady=(0, 15))

            self.entry = tk.Entry(
                main_frame,
                textvariable=self.password_var,
                show="*",
                justify="center",
                font=FONT_ENTRY,
                width=20
            )
            self.entry.pack(pady=(0, 10))
            self.entry.focus_set()

            submit_button = tk.Button(
                main_frame,
                text="Submit",
                command=self.check_password,
                font=("Arial", 14)
            )
            submit_button.pack()

    # Keybinds (incase we forget the password)
    def bind_keys(self):
        for window in self.overlay_windows:
            window.bind("<Return>", lambda event: self.check_password())
            window.bind("<Control-slash>", self.force_hide)   # Ctrl + /
            window.bind("<Control-F6>", self.force_show)      # Ctrl + F6

    # Password logic
    def check_password(self):
        entered = self.password_var.get()

        if entered == PASSWORD:
            self.hide_overlay()
        else:
            self.flash_wrong()

    # If they mess up
    def flash_wrong(self):
        self.label.config(text=WRONG_TEXT, fg=ERROR_COLOR)
        self.entry.delete(0, tk.END)
        self.root.after(900, self.reset_prompt)

    def reset_prompt(self):
        self.label.config(text="Enter Password", fg=TEXT_COLOR)

    # Visibility
    def hide_overlay(self, event=None):
        for window in self.overlay_windows:
            window.withdraw()

    def show_overlay(self):
        for window in self.overlay_windows:
            window.deiconify()
            window.attributes("-topmost", True)

        self.password_var.set("")
        self.label.config(text="Enter Password", fg=TEXT_COLOR)
        self.entry.focus_set()

    def force_hide(self, event=None):
        self.hide_overlay()

    def force_show(self, event=None):
        self.show_overlay()

    # Protection (used later when I add more)
    def disable_close(self):
        pass

# Initiation
if __name__ == "__main__":
    root = tk.Tk()
    app = LockOverlay(root)
    root.mainloop()
