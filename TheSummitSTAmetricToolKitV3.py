# The Summit STA Metric ToolKit - V3 "Summit Hub" edition
#
# All 100 calculations from V2 are here unchanged (same numbering, same
# formulas). New in V3 is the interface:
#   - the SUMMIT HUB: 14 routes orbit a glowing summit beacon - click one
#   - the WORKBENCH: pick a calculation, fill in the boxes, press Calculate
#   - answers count up, and every calculation you finish raises your
#     altitude (and your rank) for the session
#
# Keep this file in the SAME folder as summit_theme.py

import math
import statistics
import tkinter as tk
from tkinter import ttk

import summit_theme as st
from summit_theme import draw_beacon

# ----------------------------------------------------------------------
# 1. THE CALCULATIONS
#    add(category, name, fields, function, message)
#    - fields: a label (decimal number) or (label, kind) where kind is
#              "int" (whole number, 0 or more) or "list" (many numbers)
#    - numbers are given automatically in order, matching your old menu
# ----------------------------------------------------------------------
CATEGORIES = []
CALCS = {}


def add(category, name, fields, func, message):
    number = str(len(CALCS) + 1)
    if category not in CATEGORIES:
        CATEGORIES.append(category)
    CALCS[number] = {
        "number": number, "category": category, "name": name,
        "fields": [f if isinstance(f, tuple) else (f, "num") for f in fields],
        "func": func, "message": message,
    }


NUMS = ("Numbers (separated by commas or spaces)", "list")

# ---- Areas (1-9) ----
add("Areas", "Area Rectangle", ["Length", "Width"], lambda l, w: l * w, "The area of the rectangle is")
add("Areas", "Area Triangle", ["Height", "Base"], lambda h, b: 1 / 2 * h * b, "The area of the triangle is")
add("Areas", "Area Circle", ["Radius"], lambda r: math.pi * r ** 2, "The area of the circle is")
add("Areas", "Area Square", ["Side length"], lambda s: s ** 2, "The area of the square is")
add("Areas", "Area Parallelogram", ["Base", "Height"], lambda b, h: b * h, "The area of the parallelogram is")
add("Areas", "Area Trapezium", ["First parallel side", "Second parallel side", "Height"],
    lambda a, b, h: ((a + b) / 2) * h, "The area of the trapezium is")
add("Areas", "Area Rhombus", ["Diagonal 1", "Diagonal 2"], lambda d1, d2: (d1 * d2) / 2, "The area of the rhombus is")
add("Areas", "Area Kite", ["Diagonal 1", "Diagonal 2"], lambda d1, d2: (d1 * d2) / 2, "The area of the kite is")
add("Areas", "Area Regular Polygon", [("Number of sides", "int"), "Side length"],
    lambda n, s: (n * s * (s / (2 * math.tan(math.pi / n)))) / 2, "The area of the regular polygon is")

# ---- Perimeters (10-18) ----
add("Perimeters", "Perimeter Rectangle", ["Length", "Width"], lambda l, w: 2 * (l + w), "The perimeter of the rectangle is")
add("Perimeters", "Perimeter Triangle", ["Side 1", "Side 2", "Side 3"], lambda a, b, c: a + b + c, "The perimeter of the triangle is")
add("Perimeters", "Circumference Circle", ["Radius"], lambda r: 2 * math.pi * r, "The circumference of the circle is")
add("Perimeters", "Perimeter Square", ["Side length"], lambda s: 4 * s, "The perimeter of the square is")
add("Perimeters", "Perimeter Parallelogram", ["Base", "Side length"], lambda b, s: 2 * (b + s), "The perimeter of the parallelogram is")
add("Perimeters", "Perimeter Trapezium", ["Side 1", "Side 2", "Side 3", "Side 4"],
    lambda a, b, c, d: a + b + c + d, "The perimeter of the trapezium is")
add("Perimeters", "Perimeter Rhombus", ["Side length"], lambda s: 4 * s, "The perimeter of the rhombus is")
add("Perimeters", "Perimeter Kite", ["First side length", "Second side length"],
    lambda a, b: (2 * a) + (2 * b), "The perimeter of the kite is")
add("Perimeters", "Perimeter Regular Polygon", [("Number of sides", "int"), "Side length"],
    lambda n, s: n * s, "The perimeter of the regular polygon is")

# ---- Volumes (19-26) ----
add("Volumes", "Volume Cube", ["Side length"], lambda s: s ** 3, "The volume of the cube is")
add("Volumes", "Volume Cuboid", ["Length", "Width", "Height"], lambda l, w, h: l * w * h, "The volume of the cuboid is")
add("Volumes", "Volume Sphere", ["Radius"], lambda r: (4 / 3) * math.pi * r ** 3, "The volume of the sphere is")
add("Volumes", "Volume Cylinder", ["Radius", "Height"], lambda r, h: math.pi * r ** 2 * h, "The volume of the cylinder is")
add("Volumes", "Volume Cone", ["Radius", "Height"], lambda r, h: (1 / 3) * math.pi * r ** 2 * h, "The volume of the cone is")
add("Volumes", "Volume Hemisphere", ["Radius"], lambda r: (2 / 3) * math.pi * r ** 3, "The volume of the hemisphere is")
add("Volumes", "Volume Pyramid", ["Base area", "Height"], lambda b, h: (1 / 3) * b * h, "The volume of the pyramid is")
add("Volumes", "Volume Prism", ["Cross-sectional area", "Length"], lambda a, l: a * l, "The volume of the prism is")

# ---- Surface areas (27-34) ----
add("Surface Areas", "Surface Area Cube", ["Side length"], lambda s: 6 * s ** 2, "The surface area of the cube is")
add("Surface Areas", "Surface Area Cuboid", ["Length", "Width", "Height"],
    lambda l, w, h: 2 * (l * w + l * h + w * h), "The surface area of the cuboid is")
add("Surface Areas", "Surface Area Sphere", ["Radius"], lambda r: 4 * math.pi * r ** 2, "The surface area of the sphere is")
add("Surface Areas", "Surface Area Cylinder", ["Radius", "Height"],
    lambda r, h: 2 * math.pi * r ** 2 + 2 * math.pi * r * h, "The surface area of the cylinder is")
add("Surface Areas", "Surface Area Cone", ["Radius", "Slant height"],
    lambda r, s: math.pi * r ** 2 + math.pi * r * s, "The surface area of the cone is")
add("Surface Areas", "Surface Area Hemisphere", ["Radius"], lambda r: 3 * math.pi * r ** 2, "The surface area of the hemisphere is")
add("Surface Areas", "Surface Area Pyramid", ["Base area", "Base perimeter", "Slant height"],
    lambda a, p, s: a + (0.5 * p * s), "The surface area of the pyramid is")
add("Surface Areas", "Surface Area Prism", ["Cross-sectional perimeter", "Cross-sectional area", "Prism length"],
    lambda p, a, l: (p * l) + (2 * a), "The surface area of the prism is")

# ---- Pythagoras (35-36) ----
add("Pythagoras", "Hypotenuse", ["Side 1", "Side 2"], lambda a, b: math.sqrt(a ** 2 + b ** 2), "The hypotenuse is")
add("Pythagoras", "Missing Side", ["Hypotenuse", "Known side"], lambda h, k: math.sqrt(h ** 2 - k ** 2), "The missing side is")

# ---- Trigonometry (37-44) - angles are in degrees ----
add("Trigonometry", "Angle From Sine", ["Opposite side", "Hypotenuse"],
    lambda o, h: math.degrees(math.asin(o / h)), "The angle (degrees) is")
add("Trigonometry", "Angle From Cosine", ["Adjacent side", "Hypotenuse"],
    lambda a, h: math.degrees(math.acos(a / h)), "The angle (degrees) is")
add("Trigonometry", "Angle From Tangent", ["Opposite side", "Adjacent side"],
    lambda o, a: math.degrees(math.atan(o / a)), "The angle (degrees) is")
add("Trigonometry", "Opposite From Sine", ["Angle (degrees)", "Hypotenuse"],
    lambda ang, h: math.sin(math.radians(ang)) * h, "The opposite side is")
add("Trigonometry", "Adjacent From Cosine", ["Angle (degrees)", "Hypotenuse"],
    lambda ang, h: math.cos(math.radians(ang)) * h, "The adjacent side is")
add("Trigonometry", "Opposite From Tangent", ["Angle (degrees)", "Adjacent side"],
    lambda ang, a: math.tan(math.radians(ang)) * a, "The opposite side is")
add("Trigonometry", "Hypotenuse From Sine", ["Angle (degrees)", "Opposite side"],
    lambda ang, o: o / math.sin(math.radians(ang)), "The hypotenuse is")
add("Trigonometry", "Hypotenuse From Cosine", ["Angle (degrees)", "Adjacent side"],
    lambda ang, a: a / math.cos(math.radians(ang)), "The hypotenuse is")

# ---- Statistics (45-52) ----
add("Statistics", "Mean", [NUMS], lambda n: sum(n) / len(n), "The mean is")
add("Statistics", "Median", [NUMS], lambda n: statistics.median(n), "The median is")
add("Statistics", "Mode", [NUMS], lambda n: statistics.mode(n), "The mode is")
add("Statistics", "Range", [NUMS], lambda n: max(n) - min(n), "The range is")
add("Statistics", "Sum", [NUMS], lambda n: sum(n), "The sum is")
add("Statistics", "Count", [NUMS], lambda n: len(n), "The count is")
add("Statistics", "Minimum", [NUMS], lambda n: min(n), "The minimum value is")
add("Statistics", "Maximum", [NUMS], lambda n: max(n), "The maximum value is")

# ---- Conversions (53-78) ----
L = "Conversions - Length"
add(L, "Millimetres to Centimetres", ["Millimetres"], lambda v: v / 10, "The value in centimetres is")
add(L, "Centimetres to Millimetres", ["Centimetres"], lambda v: v * 10, "The value in millimetres is")
add(L, "Centimetres to Metres", ["Centimetres"], lambda v: v / 100, "The value in metres is")
add(L, "Metres to Centimetres", ["Metres"], lambda v: v * 100, "The value in centimetres is")
add(L, "Metres to Kilometres", ["Metres"], lambda v: v / 1000, "The value in kilometres is")
add(L, "Kilometres to Metres", ["Kilometres"], lambda v: v * 1000, "The value in metres is")

W = "Conversions - Weight"
add(W, "Milligrams to Grams", ["Milligrams"], lambda v: v / 1000, "The value in grams is")
add(W, "Grams to Milligrams", ["Grams"], lambda v: v * 1000, "The value in milligrams is")
add(W, "Grams to Kilograms", ["Grams"], lambda v: v / 1000, "The value in kilograms is")
add(W, "Kilograms to Grams", ["Kilograms"], lambda v: v * 1000, "The value in grams is")
add(W, "Kilograms to Tonnes", ["Kilograms"], lambda v: v / 1000, "The value in tonnes is")
add(W, "Tonnes to Kilograms", ["Tonnes"], lambda v: v * 1000, "The value in kilograms is")
add(W, "Kilograms to Pounds", ["Kilograms"], lambda v: v * 2.20462, "The value in pounds is")
add(W, "Pounds to Kilograms", ["Pounds"], lambda v: v / 2.20462, "The value in kilograms is")

T = "Conversions - Temperature"
add(T, "Celsius to Fahrenheit", ["Celsius"], lambda c: (c * 9 / 5) + 32, "The value in Fahrenheit is")
add(T, "Fahrenheit to Celsius", ["Fahrenheit"], lambda f: (f - 32) * 5 / 9, "The value in Celsius is")
add(T, "Celsius to Kelvin", ["Celsius"], lambda c: c + 273.15, "The value in Kelvin is")
add(T, "Kelvin to Celsius", ["Kelvin"], lambda k: k - 273.15, "The value in Celsius is")
add(T, "Fahrenheit to Kelvin", ["Fahrenheit"], lambda f: (f - 32) * 5 / 9 + 273.15, "The value in Kelvin is")
add(T, "Kelvin to Fahrenheit", ["Kelvin"], lambda k: (k - 273.15) * 9 / 5 + 32, "The value in Fahrenheit is")

TM = "Conversions - Time"
add(TM, "Seconds to Minutes", ["Seconds"], lambda v: v / 60, "The value in minutes is")
add(TM, "Minutes to Seconds", ["Minutes"], lambda v: v * 60, "The value in seconds is")
add(TM, "Minutes to Hours", ["Minutes"], lambda v: v / 60, "The value in hours is")
add(TM, "Hours to Minutes", ["Hours"], lambda v: v * 60, "The value in minutes is")
add(TM, "Hours to Days", ["Hours"], lambda v: v / 24, "The value in days is")
add(TM, "Days to Hours", ["Days"], lambda v: v * 24, "The value in hours is")

# ---- Finance (79-88) ----
add("Finance", "Percentage", ["Value", "Total"], lambda v, t: (v / t) * 100, "The percentage is")
add("Finance", "Percentage Increase", ["Original value", "New value"],
    lambda o, n: ((n - o) / o) * 100, "The percentage increase is")
add("Finance", "Percentage Decrease", ["Original value", "New value"],
    lambda o, n: ((o - n) / o) * 100, "The percentage decrease is")
add("Finance", "Profit", ["Cost price", "Selling price"], lambda c, s: s - c, "The profit is")
add("Finance", "Loss", ["Cost price", "Selling price"], lambda c, s: c - s, "The loss is")
add("Finance", "VAT", ["Original price", "VAT percentage"],
    lambda p, v: p + (p * v / 100), "The price including VAT is")
add("Finance", "Discount", ["Original price", "Discount percentage"],
    lambda p, d: p - (p * d / 100), "The discounted price is")
add("Finance", "Markup", ["Cost price", "Markup percentage"],
    lambda c, m: c + (c * m / 100), "The selling price is")
add("Finance", "Markdown", ["Original price", "Markdown percentage"],
    lambda p, m: p - (p * m / 100), "The markdown price is")
add("Finance", "Break Even", ["Fixed costs", "Selling price per unit", "Variable cost per unit"],
    lambda f, s, v: f / (s - v), "The break-even point (units) is")

# ---- Probability (89-94) ----
add("Probability", "Probability", ["Favourable outcomes", "Total outcomes"], lambda f, t: f / t, "The probability is")
add("Probability", "Probability Percentage", ["Favourable outcomes", "Total outcomes"],
    lambda f, t: (f / t) * 100, "The probability percentage is")
add("Probability", "Dice Probability", ["Favourable outcomes (out of 6)"], lambda f: f / 6, "The probability is")
add("Probability", "Coin Probability", ["Favourable outcomes (out of 2)"], lambda f: f / 2, "The probability is")
add("Probability", "Permutations", [("n", "int"), ("r", "int")],
    lambda n, r: (check_size(n), math.factorial(n) // math.factorial(n - r))[1], "The permutations are")
add("Probability", "Combinations", [("n", "int"), ("r", "int")],
    lambda n, r: (check_size(n), math.factorial(n) // (math.factorial(r) * math.factorial(n - r)))[1],
    "The combinations are")


# ---- Algebra (95-100) ----
MAX_N = 20000    # keeps factorials / permutations from freezing the window


def check_size(*numbers):
    if any(n > MAX_N for n in numbers):
        raise ValueError(f"number too large (max {MAX_N:,})")


def cube_root(x):
    # Works for negative numbers too (a plain x ** (1/3) gives a complex number)
    return math.copysign(abs(x) ** (1 / 3), x)


add("Algebra", "Powers", ["Number", "Power"], lambda n, p: n ** p, "The answer is")
add("Algebra", "Square Root", ["Number"], lambda n: math.sqrt(n), "The square root is")
add("Algebra", "Cube Root", ["Number"], cube_root, "The cube root is")
add("Algebra", "Logarithm", ["Number"], lambda n: math.log10(n), "The logarithm (base 10) is")
add("Algebra", "Linear Equation", ["a", "b", "c"], lambda a, b, c: (c - b) / a, "For ax + b = c, x =")
add("Algebra", "Factorial", [("Number", "int")], lambda n: (check_size(n), math.factorial(n))[1],
    "The factorial is")


# ----------------------------------------------------------------------
# 2. HELPERS: reading numbers and formatting answers
# ----------------------------------------------------------------------
def to_number(text):
    try:
        value = float(text.replace(",", ""))
    except ValueError:
        raise ValueError("must be a number")
    if not math.isfinite(value):
        raise ValueError("must be a finite number")
    return value


def parse_value(text, kind):
    """Turn the typed text into a number (or list of numbers)."""
    text = text.strip()
    if not text:
        raise ValueError("required")
    if kind == "list":
        parts = text.replace(",", " ").split()
        try:
            values = [float(p) for p in parts]
        except ValueError:
            raise ValueError("enter numbers separated by commas or spaces")
        if not all(math.isfinite(v) for v in values):
            raise ValueError("enter finite numbers only")
        return values
    value = to_number(text)
    if kind == "int":
        if value != int(value) or value < 0:
            raise ValueError("must be a whole number (0 or more)")
        return int(value)
    return value


def format_value(value, decimals="Auto"):
    if isinstance(value, int) and abs(value) >= 10 ** 15:
        # very large whole numbers: show as 1.234567890e+123 (also avoids Python's long-number limit)
        exponent = int(math.floor(math.log10(abs(value))))
        mantissa = 10 ** (math.log10(abs(value)) - exponent)
        return f"{'-' if value < 0 else ''}{mantissa:.9f}e+{exponent}"
    if decimals != "Auto":
        return f"{value:,.{int(decimals)}f}"
    if isinstance(value, int):
        return f"{value:,}"
    if float(value).is_integer() and abs(value) < 1e15:
        return f"{int(value):,}"
    return f"{value:,.10g}"


# ----------------------------------------------------------------------
# 3. THE LOOK: colours for each route, and small helpers
# ----------------------------------------------------------------------
ROUTE_COLOURS = {}


ROUTE_PALETTE = (st.AURORA, st.SKYBLUE, st.VIOLET, st.ROSE, st.GLOW, "#7ee787", st.EMBER,
                 "#6e9bff", "#c78bff", "#f2d56b", "#4fd1e8", "#ff9ecb", "#8fe3a4", "#b3a5ff")


def route_colour(category):
    if category not in ROUTE_COLOURS:
        ROUTE_COLOURS[category] = ROUTE_PALETTE[len(ROUTE_COLOURS) % len(ROUTE_PALETTE)]
    return ROUTE_COLOURS[category]


def pretty(category):
    return category.replace("Conversions - ", "Convert: ")


def count_in(category):
    return sum(1 for c in CALCS.values() if c["category"] == category)


RANKS = ((5, "Hiker"), (15, "Trekker"), (30, "Mountaineer"), (10 ** 9, "Summiteer"))


# ----------------------------------------------------------------------
# 4. THE WINDOW
# ----------------------------------------------------------------------
class ToolkitApp(tk.Tk):
    NODE_W, NODE_H = 176, 46

    def __init__(self):
        super().__init__()
        st.setup_fonts(self)
        st.style_ttk(self)
        self.title("The Summit STA Metric ToolKit")
        st.setup_window(self, 1120, 740, 1000, 680)
        self.configure(bg=st.BG_DEEP)

        self.mode = "hub"          # "hub", "bench" or "bye"
        self.current = None        # number of the calculation on screen
        self.entries = []          # (label, kind, StringVar) for each input box
        self.last = None           # (message, value) of the latest answer
        self.history_items = []    # newest first
        self.done = 0              # calculations finished this session
        self.decimals = tk.StringVar(value="Auto")
        self.search = tk.StringVar()
        self.bench = []            # widgets of the workbench

        # hub animation state
        self.angle = -math.pi / 2
        self.speed = 1.0
        self.hover = None
        self.hits = []

        self.bg = st.Backdrop(self)
        self.bg.pack(fill="both", expand=True)
        self.bg.add_frame_callback(self._hub_frame)
        self.bg.bind("<Motion>", self._hub_motion, add="+")
        self.bg.bind("<Button-1>", self._hub_click, add="+")
        self.bind("<Escape>", lambda e: self.show_hub() if self.mode == "bench" else None)

        self.build_topbar()
        self.search.trace_add("write", self._on_search)
        self.show_hub()

    # ---------- the top bar (always visible) ----------
    def build_topbar(self):
        self.topbar = tk.Frame(self.bg, bg=st.BG)
        self.topbar.place(**st.place_px(dict(x=0, y=0, relwidth=1, height=62)))
        tk.Frame(self.topbar, bg=st.LINE, height=st.px(1)).pack(side="bottom", fill="x")
        inner = tk.Frame(self.topbar, bg=st.BG)
        inner.pack(fill="both", expand=True, padx=st.px(20))

        brand = tk.Frame(inner, bg=st.BG)
        brand.pack(side="left", pady=st.px(8))
        tk.Label(brand, text="▲  T H E   S U M M I T", font=st.ui(8, "bold"), fg=st.AURORA, bg=st.BG).pack(anchor="w")
        tk.Label(brand, text="STA Metric ToolKit", font=st.display(16), fg=st.TEXT, bg=st.BG).pack(anchor="w")

        st.GlowButton(inner, "Exit", self.exit_app, width=76, height=38, kind="danger", bg=st.BG).pack(
            side="right", pady=st.px(12))
        st.GlowButton(inner, "Summit Hub", self.show_hub, width=118, height=38, kind="ghost", bg=st.BG).pack(
            side="right", padx=st.px(10), pady=st.px(12))
        search_box = tk.Frame(inner, bg=st.BG)
        search_box.pack(side="right", padx=(st.px(0), st.px(6)))
        tk.Label(search_box, text="Search", font=st.ui(10), fg=st.MUTED, bg=st.BG).pack(side="left", padx=(st.px(0), st.px(8)))
        self.search_entry = st.make_entry(search_box, self.search, width=24, font=st.ui(11))
        self.search_entry.pack(side="left", ipady=st.px(5))
        self.altitude = tk.Label(inner, text="", font=st.ui(10, "bold"), fg=st.GLOW, bg=st.BG)
        self.altitude.pack(side="right", padx=st.px(24))
        self.refresh_altitude()

    def refresh_altitude(self):
        rank = next(name for limit, name in RANKS if self.done < limit)
        self.altitude.config(text=f"Altitude {self.done * 100:,} m   -   {rank}")

    # ---------- screens ----------
    def clear_bench(self):
        for w in self.bench:
            w.destroy()
        self.bench = []

    def show_hub(self):
        if self.mode == "bye":
            return
        self.clear_bench()
        self.mode = "hub"
        self.search.set("")

    def show_bench(self, category=None):
        self.mode = "bench"
        self.bg.delete("hub")
        self.bg.delete("hubbeacon")
        self.bg.configure(cursor="")
        if not self.bench:
            self.build_bench()
        self.populate_tree()
        if category:
            self.tree.item("cat:" + category, open=True)
            first = next(c["number"] for c in CALCS.values() if c["category"] == category)
            self.tree.selection_set(first)
            self.tree.see(first)

    def _on_search(self, *args):
        if self.search.get().strip() and self.mode == "hub":
            self.show_bench()
        elif self.mode == "bench":
            self.populate_tree()

    def exit_app(self):
        self.mode = "bye"
        self.clear_bench()
        self.topbar.place_forget()
        self.bg.delete("hub")
        self.bg.delete("hubbeacon")
        self.bg.set_beacon(0.5, 250, 62)
        cx = self.bg.winfo_width() / 2
        self.bg.create_text(cx, 400, text="Thank you for using The Summit STA Metric ToolKit.",
                            fill=st.TEXT, font=st.display(20), tags="bye")
        self.bg.create_text(cx, 440, text="You can always come back.", fill=st.MUTED, font=st.ui(13), tags="bye")
        self.after(1700, self.destroy)

    # ---------- the orbiting hub ----------
    def _hub_frame(self, c, t):
        if self.mode != "hub":
            return
        w, h = c.winfo_width(), c.winfo_height()
        if w < 300 or h < 300:
            return
        c.delete("hub")
        c.delete("hubbeacon")
        self.speed += ((0.0 if self.hover else 1.0) - self.speed) * 0.12
        self.angle += 0.0065 * self.speed

        avail = h - 62
        cx, ring_cy = w / 2, 62 + avail * 0.58
        ry = min(avail * 0.20, 142)
        rx = min(w * 0.40, 440)
        br = min(avail * 0.13, 76)
        by = ring_cy - ry * 0.45 - br * 0.35

        c.create_text(cx, 62 + avail * 0.105, text="Where would you like to climb?", fill=st.TEXT,
                      font=st.display(28), tags="hub")
        sub = "100 calculations, 14 routes. Click a route on the ring to begin, or use Search."
        if self.hover:
            sub = f"{pretty(self.hover)}  -  {count_in(self.hover)} calculations. Click to open."
        c.create_text(cx, 62 + avail * 0.105 + 36, text=sub, fill=st.GLOW if self.hover else st.MUTED,
                      font=st.ui(12, "bold" if self.hover else "normal"), tags="hub")

        # the orbit path
        c.create_oval(cx - rx, ring_cy - ry, cx + rx, ring_cy + ry, outline=st.LINE, width=1, dash=(3, 7), tags="hub")

        n = len(CATEGORIES)
        placed = []
        for i, cat in enumerate(CATEGORIES):
            a = self.angle + 2 * math.pi * i / n
            z = (math.sin(a) + 1) / 2                      # 0 = far side, 1 = nearest
            placed.append((z, cat, cx + rx * math.cos(a), ring_cy + ry * math.sin(a)))
        placed.sort()
        back = [p for p in placed if p[0] < 0.5]
        front = [p for p in placed if p[0] >= 0.5]

        self.hits = []
        for p in back:
            self._draw_node(c, *p)
        draw_beacon(c, cx, by, br, t, tag="hubbeacon")
        for p in front:
            self._draw_node(c, *p)

    def _draw_node(self, c, z, cat, x, y):
        s = 0.74 + 0.26 * z
        hw, hh = self.NODE_W * s / 2, self.NODE_H * s / 2
        accent = route_colour(cat)
        hot = cat == self.hover
        fill = st.mix(st.PANEL, accent, 0.30 if hot else 0.08 + 0.10 * z)
        edge = accent if hot else st.mix(st.LINE, accent, z * 0.8)
        st.round_rect(c, x - hw, y - hh, x + hw, y + hh, r=14 * s, fill=fill, outline=edge, width=2 if hot else 1, tags="hub")
        shade = st.mix(st.MUTED, st.TEXT, z)
        c.create_text(x, y - 6 * s, text=pretty(cat), fill=st.ICE if hot else shade,
                      font=st.ui(max(8, round(11 * s)), "bold"), tags="hub")
        c.create_text(x, y + 11 * s, text=f"{count_in(cat)} calculations", fill=accent if hot else st.MUTED,
                      font=st.ui(max(7, round(8 * s))), tags="hub")
        self.hits.append((x - hw, y - hh, x + hw, y + hh, cat))

    def _hit(self, x, y):
        for x1, y1, x2, y2, cat in reversed(self.hits):    # nearest nodes were drawn last
            if x1 <= x <= x2 and y1 <= y <= y2:
                return cat
        return None

    def _hub_motion(self, event):
        if self.mode != "hub":
            return
        self.hover = self._hit(event.x / st.S, event.y / st.S)
        self.bg.configure(cursor="hand2" if self.hover else "")

    def _hub_click(self, event):
        if self.mode != "hub":
            return
        cat = self._hit(event.x / st.S, event.y / st.S)
        if cat:
            self.show_bench(cat)

    # ---------- the workbench ----------
    def hold(self, widget, **place):
        widget.place(**st.place_px(place))
        self.bench.append(widget)
        return widget

    def build_bench(self):
        # -- left: the list of calculations --
        left = st.card(self.bg)
        self.hold(left, x=22, y=80, width=330, relheight=1, height=-102)
        st.rise(left, dy=14, ms=260)
        left.rowconfigure(1, weight=1)
        left.columnconfigure(0, weight=1)
        tk.Label(left, text="CALCULATIONS", font=st.ui(8, "bold"), fg=st.MUTED, bg=st.PANEL).grid(
            row=0, column=0, sticky="w", padx=st.px(16), pady=(st.px(14), st.px(4)))
        frame = tk.Frame(left, bg=st.PANEL)
        frame.grid(row=1, column=0, sticky="nsew", padx=(st.px(8), st.px(4)), pady=(st.px(0), st.px(10)))
        frame.rowconfigure(0, weight=1)
        frame.columnconfigure(0, weight=1)
        self.tree = ttk.Treeview(frame, show="tree", selectmode="browse", style="Summit.Treeview")
        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview, style="Summit.Vertical.TScrollbar")
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.column("#0", width=st.px(270))
        self.tree.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # -- right: inputs, result, history --
        right = st.card(self.bg)
        self.hold(right, x=370, y=80, relwidth=1, width=-392, relheight=1, height=-102)
        st.rise(right, dy=14, ms=260, delay=50)
        body = tk.Frame(right, bg=st.PANEL)
        body.pack(fill="both", expand=True, padx=st.px(26), pady=st.px(20))

        self.cat_lbl = tk.Label(body, text="", font=st.ui(9, "bold"), fg=st.AURORA, bg=st.PANEL)
        self.cat_lbl.pack(anchor="w")
        self.title_lbl = tk.Label(body, text="Choose a calculation", font=st.display(22), fg=st.TEXT, bg=st.PANEL)
        self.title_lbl.pack(anchor="w")
        self.hint_lbl = tk.Label(body, text="Pick one from the list on the left, or type in the search box.",
                                 font=st.ui(10), fg=st.MUTED, bg=st.PANEL, wraplength=st.px(640), justify="left")
        self.hint_lbl.pack(anchor="w", pady=(st.px(2), st.px(12)))

        self.form = tk.Frame(body, bg=st.PANEL)
        self.form.pack(fill="x")
        self.form.columnconfigure(1, weight=1)

        buttons = tk.Frame(body, bg=st.PANEL)
        buttons.pack(fill="x", pady=st.px(14))
        self.calc_btn = st.GlowButton(buttons, "Calculate", self.calculate, width=130, height=42)
        self.calc_btn.pack(side="left")
        self.clear_btn = st.GlowButton(buttons, "Clear", self.clear_inputs, width=90, height=42, kind="ghost")
        self.clear_btn.pack(side="left", padx=st.px(8))
        self.copy_btn = st.GlowButton(buttons, "Copy result", self.copy_result, width=120, height=42, kind="ghost")
        self.copy_btn.pack(side="left")
        for b in (self.calc_btn, self.clear_btn, self.copy_btn):
            b.set_enabled(False)
        box = ttk.Combobox(buttons, textvariable=self.decimals, width=6, state="readonly",
                           style="Summit.TCombobox", values=["Auto", "0", "1", "2", "3", "4", "5", "6"])
        box.pack(side="right")
        box.bind("<<ComboboxSelected>>", lambda e: self.refresh_result())
        tk.Label(buttons, text="Decimal places", font=st.ui(10), fg=st.MUTED, bg=st.PANEL).pack(side="right", padx=(st.px(0), st.px(8)))

        # the result panel
        self.result_box = tk.Frame(body, bg=st.FIELD)
        self.result_box.pack(fill="x", pady=(st.px(0), st.px(14)))
        self.stripe = tk.Frame(self.result_box, bg=st.LINE, width=st.px(5))
        self.stripe.pack(side="left", fill="y")
        res = tk.Frame(self.result_box, bg=st.FIELD)
        res.pack(side="left", fill="both", expand=True, padx=st.px(18), pady=st.px(12))
        self.msg_lbl = tk.Label(res, text="Your answer will appear here.", font=st.ui(11), fg=st.MUTED,
                                bg=st.FIELD, anchor="w", justify="left", wraplength=st.px(620))
        self.msg_lbl.pack(fill="x")
        self.value_lbl = tk.Label(res, text="", font=st.display(30), fg=st.AURORA, bg=st.FIELD, anchor="w")
        self.value_lbl.pack(fill="x")

        # history
        head = tk.Frame(body, bg=st.PANEL)
        head.pack(fill="x")
        tk.Label(head, text="HISTORY  (newest first)", font=st.ui(8, "bold"), fg=st.MUTED, bg=st.PANEL).pack(side="left")
        st.GlowButton(head, "Clear history", self.clear_history, width=108, height=28, kind="ghost",
                      font=st.ui(9, "bold")).pack(side="right")
        hist = tk.Frame(body, bg=st.FIELD, highlightthickness=1, highlightbackground=st.LINE)
        hist.pack(fill="both", expand=True, pady=(st.px(6), st.px(0)))
        self.history = tk.Listbox(hist, height=5, font=st.mono(10), activestyle="none", bg=st.FIELD, fg=st.TEXT,
                                  selectbackground=st.PANEL_HI, selectforeground=st.AURORA, relief="flat",
                                  highlightthickness=0, bd=0)
        hs = ttk.Scrollbar(hist, orient="vertical", command=self.history.yview, style="Summit.Vertical.TScrollbar")
        self.history.configure(yscrollcommand=hs.set)
        hs.pack(side="right", fill="y")
        self.history.pack(side="left", fill="both", expand=True, padx=st.px(6), pady=st.px(6))
        for line in self.history_items:
            self.history.insert("end", line)

        # restore the calculation that was open (after a trip back to the hub)
        if self.current is not None:
            number, self.current = self.current, None
            self.load_calc(number)

    # ---------- the menu tree ----------
    def populate_tree(self):
        term = self.search.get().strip().lower()
        self.tree.delete(*self.tree.get_children())
        for category in CATEGORIES:
            items = [c for c in CALCS.values() if c["category"] == category and
                     (not term or term in c["name"].lower() or term in category.lower()
                      or term == c["number"])]
            if not items:
                continue
            parent = self.tree.insert("", "end", iid="cat:" + category, text=category, open=bool(term))
            for c in items:
                self.tree.insert(parent, "end", iid=c["number"], text=f'{c["number"]}. {c["name"]}')
        if self.current is not None and self.tree.exists(self.current):
            self.tree.item("cat:" + CALCS[self.current]["category"], open=True)
            self.tree.selection_set(self.current)

    def on_select(self, event=None):
        selection = self.tree.selection()
        if not selection:
            return
        iid = selection[0]
        if iid.startswith("cat:"):  # clicking a category opens / closes it
            self.tree.item(iid, open=not self.tree.item(iid, "open"))
            return
        if iid != self.current:
            self.load_calc(iid)

    # ---------- showing one calculation ----------
    def load_calc(self, number):
        calc = CALCS[number]
        self.current = number
        colour = route_colour(calc["category"])
        self.cat_lbl.config(text=pretty(calc["category"]).upper(), fg=colour)
        self.title_lbl.config(text=f'{number}. {calc["name"]}')
        self.hint_lbl.config(text="Fill in every box, then press Calculate (or press Enter).")

        for widget in self.form.winfo_children():
            widget.destroy()
        self.entries = []
        first_entry = None
        for row, (label, kind) in enumerate(calc["fields"]):
            tk.Label(self.form, text=label, font=st.ui(11), fg=st.TEXT, bg=st.PANEL).grid(
                row=row, column=0, sticky="w", pady=st.px(6), padx=(st.px(0), st.px(16)))
            var = tk.StringVar()
            entry = st.make_entry(self.form, var, font=st.ui(12))
            entry.grid(row=row, column=1, sticky="ew", pady=st.px(6), ipady=st.px(6))
            entry.bind("<Return>", lambda e: self.calculate())
            if kind == "int":
                tk.Label(self.form, text="whole number", font=st.ui(9), fg=st.MUTED, bg=st.PANEL).grid(
                    row=row, column=2, padx=st.px(10))
            self.entries.append((label, kind, var))
            first_entry = first_entry or entry

        for b in (self.calc_btn, self.clear_btn):
            b.set_enabled(True)
        self.copy_btn.set_enabled(False)
        self.last = None
        self.stripe.config(bg=colour)
        self.msg_lbl.config(text="Your answer will appear here.", fg=st.MUTED, font=st.ui(11))
        self.value_lbl.config(text="")
        if first_entry:
            first_entry.focus()

    # ---------- doing the maths ----------
    def calculate(self):
        if self.current is None:
            return
        calc = CALCS[self.current]

        values, problems = [], []
        for label, kind, var in self.entries:
            try:
                values.append(parse_value(var.get(), kind))
            except ValueError as error:
                problems.append(f"{label}: {error}")
        if problems:
            self.show_error("Please check your input:\n" + "\n".join(problems))
            return

        try:
            result = calc["func"](*values)
        except ZeroDivisionError:
            self.show_error("That would mean dividing by zero. Please check your values.")
            return
        except (ValueError, OverflowError) as error:
            self.show_error(f"These values don't work for this calculation. ({error})")
            return
        if isinstance(result, complex):
            self.show_error("The answer is not a real number for these values.")
            return

        self.last = (calc["message"], result)
        self.show_result(animate=True)
        self.copy_btn.set_enabled(True)

        typed = ", ".join(var.get().strip() for _, _, var in self.entries)
        line = (f'{calc["number"]}. {calc["name"]} ({typed}) = '
                f'{format_value(result, self.decimals.get())}')
        self.history_items.insert(0, line)
        self.history.insert(0, line)
        self.done += 1
        self.refresh_altitude()

    def show_result(self, animate=False):
        message, value = self.last
        decimals = self.decimals.get()
        self.stripe.config(bg=st.AURORA)
        self.msg_lbl.config(text=message, fg=st.MUTED, font=st.ui(11))

        def setter(v):
            if v == value:
                self.value_lbl.config(text=format_value(value, decimals))
            else:
                self.value_lbl.config(text=format_value(v, decimals if decimals != "Auto" else "2"))
        if animate and abs(value) < 1e12:
            st.tween(self.value_lbl, 0, value, setter, ms=550)
        else:
            setter(value)

    def refresh_result(self):
        if self.last:
            self.show_result()

    def show_error(self, text):
        self.last = None
        self.copy_btn.set_enabled(False)
        self.stripe.config(bg=st.DANGER)
        self.value_lbl.config(text="")
        self.msg_lbl.config(text=text, fg=st.DANGER, font=st.ui(11, "bold"))

    # ---------- buttons ----------
    def clear_inputs(self):
        for _, _, var in self.entries:
            var.set("")
        self.last = None
        self.value_lbl.config(text="")
        self.msg_lbl.config(text="Your answer will appear here.", fg=st.MUTED, font=st.ui(11))
        self.stripe.config(bg=route_colour(CALCS[self.current]["category"]))
        self.copy_btn.set_enabled(False)
        for child in self.form.winfo_children():
            if isinstance(child, tk.Entry):
                child.focus()
                break

    def copy_result(self):
        if self.last:
            message, value = self.last
            self.clipboard_clear()
            self.clipboard_append(format_value(value, self.decimals.get()))
            self.copy_btn.set_text("Copied!")
            self.after(1200, lambda: self.copy_btn.winfo_exists() and self.copy_btn.set_text("Copy result"))

    def clear_history(self):
        self.history_items = []
        self.history.delete(0, "end")


if __name__ == "__main__":
    ToolkitApp().mainloop()
