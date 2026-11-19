# The Summit STA Metric ToolKit - Tkinter version
#
# One self-contained file: it holds all 100 calculations from your original
# toolkit (same numbering, same formulas) and gives them a point-and-click
# interface. It does NOT need any of the STA_*.py files.

import math
import statistics
import tkinter as tk
from tkinter import ttk, messagebox

GREEN = "#006a4d"
RED = "#b3261e"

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
    lambda n, r: math.factorial(n) // math.factorial(n - r), "The permutations are")
add("Probability", "Combinations", [("n", "int"), ("r", "int")],
    lambda n, r: math.factorial(n) // (math.factorial(r) * math.factorial(n - r)), "The combinations are")


# ---- Algebra (95-100) ----
def cube_root(x):
    # Works for negative numbers too (a plain x ** (1/3) gives a complex number)
    return math.copysign(abs(x) ** (1 / 3), x)


add("Algebra", "Powers", ["Number", "Power"], lambda n, p: n ** p, "The answer is")
add("Algebra", "Square Root", ["Number"], lambda n: math.sqrt(n), "The square root is")
add("Algebra", "Cube Root", ["Number"], cube_root, "The cube root is")
add("Algebra", "Logarithm", ["Number"], lambda n: math.log10(n), "The logarithm (base 10) is")
add("Algebra", "Linear Equation", ["a", "b", "c"], lambda a, b, c: (c - b) / a, "For ax + b = c, x =")
add("Algebra", "Factorial", [("Number", "int")], lambda n: math.factorial(n), "The factorial is")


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
    if decimals != "Auto":
        return f"{value:,.{int(decimals)}f}"
    if isinstance(value, int):
        return f"{value:,}"
    if float(value).is_integer() and abs(value) < 1e15:
        return f"{int(value):,}"
    return f"{value:,.10g}"


# ----------------------------------------------------------------------
# 3. THE WINDOW
# ----------------------------------------------------------------------
class ToolkitApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("The Summit STA Metric ToolKit")
        self.geometry("1000x680")
        self.minsize(880, 600)

        style = ttk.Style(self)
        style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), foreground=GREEN)
        style.configure("Head.TLabel", font=("Segoe UI", 15, "bold"))
        style.configure("Sub.TLabel", font=("Segoe UI", 10))

        self.current = None        # number of the calculation on screen
        self.entries = []          # (label, kind, StringVar) for each input box
        self.last = None           # (message, value) of the latest answer
        self.decimals = tk.StringVar(value="Auto")
        self.search = tk.StringVar()

        self.build_ui()
        self.populate_tree()
        self.search.trace_add("write", lambda *a: self.populate_tree())

    # ---------- building the screen ----------
    def build_ui(self):
        top = ttk.Frame(self, padding=(16, 12, 16, 4))
        top.pack(fill="x")
        ttk.Label(top, text="The Summit STA Metric ToolKit", style="Title.TLabel").pack(anchor="w")
        ttk.Label(top, text="100 calculations: choose one on the left, fill in the boxes, press Calculate.",
                  style="Sub.TLabel").pack(anchor="w")

        body = ttk.Frame(self, padding=(16, 8, 16, 8))
        body.pack(fill="both", expand=True)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        # -- left: search + menu tree --
        left = ttk.Frame(body)
        left.grid(row=0, column=0, sticky="ns", padx=(0, 14))
        left.rowconfigure(1, weight=1)
        search_row = ttk.Frame(left)
        search_row.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        ttk.Label(search_row, text="Search:").pack(side="left")
        ttk.Entry(search_row, textvariable=self.search, width=26).pack(side="left", padx=(6, 0))

        tree_frame = ttk.Frame(left)
        tree_frame.grid(row=1, column=0, sticky="ns")
        tree_frame.rowconfigure(0, weight=1)
        self.tree = ttk.Treeview(tree_frame, show="tree", selectmode="browse", height=22)
        scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.column("#0", width=290)
        self.tree.grid(row=0, column=0, sticky="ns")
        scroll.grid(row=0, column=1, sticky="ns")
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # -- right: inputs, result, history --
        right = ttk.Frame(body)
        right.grid(row=0, column=1, sticky="nsew")
        right.columnconfigure(0, weight=1)

        self.title_lbl = ttk.Label(right, text="Choose a calculation", style="Head.TLabel")
        self.title_lbl.grid(row=0, column=0, sticky="w")
        self.hint_lbl = ttk.Label(right, text="Pick one from the list on the left, or type in the search box.",
                                  style="Sub.TLabel", wraplength=560)
        self.hint_lbl.grid(row=1, column=0, sticky="w", pady=(2, 10))

        self.form = ttk.Frame(right)
        self.form.grid(row=2, column=0, sticky="ew")
        self.form.columnconfigure(1, weight=1)

        buttons = ttk.Frame(right)
        buttons.grid(row=3, column=0, sticky="ew", pady=10)
        self.calc_btn = ttk.Button(buttons, text="Calculate", command=self.calculate, state="disabled")
        self.calc_btn.pack(side="left")
        self.clear_btn = ttk.Button(buttons, text="Clear", command=self.clear_inputs, state="disabled")
        self.clear_btn.pack(side="left", padx=6)
        self.copy_btn = ttk.Button(buttons, text="Copy result", command=self.copy_result, state="disabled")
        self.copy_btn.pack(side="left")
        box = ttk.Combobox(buttons, textvariable=self.decimals, width=6, state="readonly",
                           values=["Auto", "0", "1", "2", "3", "4", "5", "6"])
        box.pack(side="right")
        box.bind("<<ComboboxSelected>>", lambda e: self.refresh_result())
        ttk.Label(buttons, text="Decimal places:").pack(side="right", padx=(0, 6))

        self.result_lbl = tk.Label(right, text="", font=("Segoe UI", 15, "bold"), fg=GREEN,
                                   anchor="w", justify="left", wraplength=560)
        self.result_lbl.grid(row=4, column=0, sticky="ew", pady=(0, 8))

        history = ttk.LabelFrame(right, text="History (newest first)", padding=6)
        history.grid(row=5, column=0, sticky="nsew")
        right.rowconfigure(5, weight=1)
        history.columnconfigure(0, weight=1)
        history.rowconfigure(0, weight=1)
        self.history = tk.Listbox(history, height=6, font=("Consolas", 10), activestyle="none")
        hscroll = ttk.Scrollbar(history, orient="vertical", command=self.history.yview)
        self.history.configure(yscrollcommand=hscroll.set)
        self.history.grid(row=0, column=0, sticky="nsew")
        hscroll.grid(row=0, column=1, sticky="ns")
        ttk.Button(history, text="Clear history",
                   command=lambda: self.history.delete(0, "end")).grid(row=1, column=0, sticky="w", pady=(6, 0))

        bottom = ttk.Frame(self, padding=(16, 0, 16, 12))
        bottom.pack(fill="x")
        ttk.Button(bottom, text="Exit", command=self.exit_app).pack(side="right")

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
        self.title_lbl.config(text=f'{number}. {calc["name"]}')
        self.hint_lbl.config(text=f'{calc["category"]}  -  fill in every box, then press Calculate '
                                  '(or press Enter).')

        for widget in self.form.winfo_children():
            widget.destroy()
        self.entries = []
        first_entry = None
        for row, (label, kind) in enumerate(calc["fields"]):
            ttk.Label(self.form, text=label + ":").grid(row=row, column=0, sticky="w", pady=5, padx=(0, 12))
            var = tk.StringVar()
            entry = ttk.Entry(self.form, textvariable=var, font=("Segoe UI", 11))
            entry.grid(row=row, column=1, sticky="ew", pady=5)
            entry.bind("<Return>", lambda e: self.calculate())
            if kind == "int":
                ttk.Label(self.form, text="whole number", style="Sub.TLabel").grid(row=row, column=2, padx=8)
            self.entries.append((label, kind, var))
            first_entry = first_entry or entry

        self.calc_btn.config(state="normal")
        self.clear_btn.config(state="normal")
        self.copy_btn.config(state="disabled")
        self.last = None
        self.result_lbl.config(text="")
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
        self.refresh_result()
        self.copy_btn.config(state="normal")

        typed = ", ".join(var.get().strip() for _, _, var in self.entries)
        self.history.insert(0, f'{calc["number"]}. {calc["name"]} ({typed}) = '
                               f'{format_value(result, self.decimals.get())}')

    def refresh_result(self):
        if self.last:
            message, value = self.last
            self.result_lbl.config(text=f"{message} {format_value(value, self.decimals.get())}",
                                   fg=GREEN, font=("Segoe UI", 15, "bold"))

    def show_error(self, text):
        self.last = None
        self.copy_btn.config(state="disabled")
        self.result_lbl.config(text=text, fg=RED, font=("Segoe UI", 11, "bold"))

    # ---------- buttons ----------
    def clear_inputs(self):
        for _, _, var in self.entries:
            var.set("")
        self.last = None
        self.result_lbl.config(text="", font=("Segoe UI", 15, "bold"))
        self.copy_btn.config(state="disabled")
        children = self.form.winfo_children()
        for child in children:
            if isinstance(child, ttk.Entry):
                child.focus()
                break

    def copy_result(self):
        if self.last:
            message, value = self.last
            self.clipboard_clear()
            self.clipboard_append(format_value(value, self.decimals.get()))

    def exit_app(self):
        messagebox.showinfo("Goodbye", "Thank you for using The Summit STA Metric ToolKit.\n"
                                       "You can always come back.")
        self.destroy()


if __name__ == "__main__":
    ToolkitApp().mainloop()
