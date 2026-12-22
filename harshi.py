import tkinter as tk
from tkinter import messagebox

# ================= PRODUCT DATABASE =================

products = [
    {
        "name": "Nova Smartphone",
        "price": 17999,
        "category": "Mobiles",
        "rating": 4.8,
        "details": "8GB RAM | 50MP Camera | 5000mAh Battery",
        "color": "#DDD6FE",
        "type": "phone",
        "interest": "Camera"
    },
    {
        "name": "Pro Laptop",
        "price": 42999,
        "category": "Laptops",
        "rating": 4.7,
        "details": "16GB RAM | 512GB SSD | Full HD Display",
        "color": "#BFDBFE",
        "type": "laptop",
        "interest": "Study"
    },
    {
        "name": "Wireless Headphones",
        "price": 2999,
        "category": "Audio",
        "rating": 4.9,
        "details": "Bluetooth | Noise Cancellation | 35H Battery",
        "color": "#A7F3D0",
        "type": "headphones",
        "interest": "Music"
    },
    {
        "name": "Smart Watch",
        "price": 3499,
        "category": "Wearables",
        "rating": 4.6,
        "details": "Heart Rate Monitor | Fitness Tracking",
        "color": "#FED7AA",
        "type": "watch",
        "interest": "Fitness"
    },
    {
        "name": "Gaming Keyboard",
        "price": 1999,
        "category": "Accessories",
        "rating": 4.5,
        "details": "RGB Lighting | Mechanical Keys | USB",
        "color": "#FBCFE8",
        "type": "keyboard",
        "interest": "Gaming"
    },
    {
        "name": "Camera Phone",
        "price": 22999,
        "category": "Mobiles",
        "rating": 4.9,
        "details": "108MP Camera | 12GB RAM | 6000mAh Battery",
        "color": "#A5F3FC",
        "type": "phone",
        "interest": "Camera"
    }
]

# ================= COLORS =================

DARK = "#142D29"
GREEN = "#176B53"
LIGHT_GREEN = "#DDEEE5"
BG = "#F4F5F1"
WHITE = "#FFFFFF"
TEXT = "#182C28"
MUTED = "#64756D"
GOLD = "#F4C773"

cart = []
saved = set()
selected_category = "All"
saved_mode = False

# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Luma Market | Smart Shopping")
root.geometry("1150x820")
root.minsize(950, 600)
root.configure(bg=BG)


# ================= BUTTON DESIGN =================

def make_button(parent, text, command, bg=GREEN, fg=WHITE):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=fg,
        activebackground=LIGHT_GREEN,
        activeforeground=DARK,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        bd=0,
        padx=14,
        pady=8,
        cursor="hand2"
    )


# ================= HEADER =================

header = tk.Frame(root, bg=DARK, padx=22, pady=18)
header.pack(fill="x")

tk.Label(
    header,
    text="LUMA MARKET",
    font=("Georgia", 23, "bold"),
    bg=DARK,
    fg=GOLD
).pack(side="left", padx=(0, 22))

search_var = tk.StringVar()
budget_var = tk.StringVar()
interest_var = tk.StringVar(value="All")

search_entry = tk.Entry(
    header,
    textvariable=search_var,
    font=("Segoe UI", 12),
    bg=WHITE,
    fg=TEXT,
    relief="flat",
    width=20
)
search_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=9,
    padx=5
)

tk.Label(
    header,
    text="Budget Rs.",
    bg=DARK,
    fg=WHITE,
    font=("Segoe UI", 10)
).pack(side="left", padx=(10, 5))

budget_entry = tk.Entry(
    header,
    textvariable=budget_var,
    font=("Segoe UI", 12),
    width=9,
    relief="flat"
)
budget_entry.pack(side="left", ipady=9)

make_button(
    header,
    "Search",
    lambda: discover(),
    bg=GOLD,
    fg=DARK
).pack(side="left", padx=10)

cart_button = make_button(
    header,
    "Cart (0)",
    lambda: show_cart(),
    bg=GREEN
)
cart_button.pack(side="right")


# ================= SCROLLABLE PAGE =================

page = tk.Frame(root, bg=BG)
page.pack(fill="both", expand=True)

scroll_canvas = tk.Canvas(
    page,
    bg=BG,
    highlightthickness=0
)
scroll_canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(
    page,
    orient="vertical",
    command=scroll_canvas.yview
)
scrollbar.pack(side="right", fill="y")

scroll_canvas.configure(yscrollcommand=scrollbar.set)

body = tk.Frame(scroll_canvas, bg=BG)

body_id = scroll_canvas.create_window(
    (0, 0),
    window=body,
    anchor="nw"
)

body.bind(
    "<Configure>",
    lambda e: scroll_canvas.configure(
        scrollregion=scroll_canvas.bbox("all")
    )
)

scroll_canvas.bind(
    "<Configure>",
    lambda e: scroll_canvas.itemconfigure(
        body_id, width=e.width
    )
)


# ================= BANNER =================

banner = tk.Canvas(
    body,
    height=180,
    bg=GREEN,
    highlightthickness=0
)
banner.pack(fill="x", padx=24, pady=20)


def draw_banner(event):
    width = event.width
    banner.delete("all")

    # Gradient background
    for x in range(0, width, 3):
        ratio = x / max(width, 1)
        r = int(20 + 25 * ratio)
        g = int(45 + 70 * ratio)
        b = int(41 + 45 * ratio)

        color = f"#{r:02x}{g:02x}{b:02x}"

        banner.create_rectangle(
            x, 0, x + 3, 180,
            fill=color,
            outline=""
        )

    # Decorative circles
    for radius in [40, 65, 90, 115]:
        banner.create_oval(
            width - 115 - radius,
            90 - radius,
            width - 115 + radius,
            90 + radius,
            outline="#609C84",
            width=1
        )

    banner.create_text(
        25, 25,
        text="PERSONAL SHOPPING",
        anchor="w",
        fill=GOLD,
        font=("Segoe UI", 10, "bold")
    )

    banner.create_text(
        25, 66,
        text="Discover your next favorite",
        anchor="w",
        fill=WHITE,
        font=("Georgia", 27, "bold")
    )

    banner.create_text(
        25, 106,
        text="Products selected for your interests and budget.",
        anchor="w",
        fill="#D9F0E3",
        font=("Segoe UI", 13)
    )

    banner.create_text(
        25, 149,
        text="CURATED COLLECTION   /   SMART PICKS",
        anchor="w",
        fill=GOLD,
        font=("Segoe UI", 10, "bold")
    )


banner.bind("<Configure>", draw_banner)


# ================= FILTERS =================

filter_frame = tk.Frame(body, bg=BG)
filter_frame.pack(fill="x", padx=24, pady=5)

tk.Label(
    filter_frame,
    text="Explore Categories",
    font=("Segoe UI", 15, "bold"),
    bg=BG,
    fg=TEXT
).pack(side="left", padx=(0, 18))

interest_menu = tk.OptionMenu(
    filter_frame,
    interest_var,
    "All", "Camera", "Study", "Gaming", "Music", "Fitness",
    command=lambda _: discover()
)
interest_menu.config(
    bg=WHITE,
    fg=GREEN,
    font=("Segoe UI", 11),
    relief="flat",
    highlightthickness=0
)
interest_menu.pack(side="right")

tk.Label(
    filter_frame,
    text="Interest",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 11)
).pack(side="right", padx=8)

category_frame = tk.Frame(body, bg=BG)
category_frame.pack(fill="x", padx=24, pady=12)

categories = [
    "All", "Mobiles", "Laptops",
    "Audio", "Wearables", "Accessories"
]

category_buttons = {}


def select_category(category):
    global selected_category, saved_mode

    selected_category = category
    saved_mode = False
    render_products()


for category in categories:
    btn = make_button(
        category_frame,
        category,
        lambda c=category: select_category(c),
        bg=WHITE,
        fg=TEXT
    )
    btn.pack(side="left", padx=(0, 7))
    category_buttons[category] = btn


# ================= PRODUCT ILLUSTRATIONS =================

def draw_product(parent, product):

    canvas = tk.Canvas(
        parent,
        height=170,
        bg=product["color"],
        highlightthickness=0
    )
    canvas.pack(fill="x")

    def paint(event):
        canvas.delete("all")

        center = event.width / 2

        def rect(x1, y1, x2, y2, color):
            canvas.create_rectangle(
                center + x1, y1,
                center + x2, y2,
                fill=color,
                outline=""
            )

        def oval(x1, y1, x2, y2, color):
            canvas.create_oval(
                center + x1, y1,
                center + x2, y2,
                fill=color,
                outline=""
            )

        # Soft background
        oval(-67, 15, 67, 149, "#F2F5F5")
        oval(-80, 149, 80, 160, "#A5B7B5")

        kind = product["type"]

        # Smartphone
        if kind == "phone":
            rect(-33, 8, 33, 152, "#475569")
            rect(-29, 12, 29, 148, "#172337")
            rect(-25, 19, 25, 140, "#8B5CF6")

            canvas.create_polygon(
                center - 25, 103,
                center + 25, 48,
                center + 25, 140,
                center - 25, 140,
                fill="#4338CA",
                outline=""
            )

            rect(-10, 19, 10, 24, "#172337")

        # Laptop
        elif kind == "laptop":
            rect(-93, 28, 93, 127, "#334155")
            rect(-87, 34, 87, 119, "#38BDF8")

            canvas.create_polygon(
                center - 87, 105,
                center - 15, 47,
                center + 87, 91,
                center + 87, 119,
                center - 87, 119,
                fill="#2563EB",
                outline=""
            )

            canvas.create_polygon(
                center - 93, 127,
                center + 93, 127,
                center + 112, 145,
                center - 112, 145,
                fill="#64748B",
                outline=""
            )

            rect(-24, 130, 24, 137, "#CBD5E1")

        # Headphones
        elif kind == "headphones":
            canvas.create_arc(
                center - 60, 15,
                center + 60, 147,
                start=0,
                extent=180,
                style="arc",
                outline="#1E293B",
                width=16
            )

            rect(-65, 78, -39, 131, "#334155")
            rect(39, 78, 65, 131, "#334155")

            rect(-59, 84, -44, 125, "#16A34A")
            rect(44, 84, 59, 125, "#16A34A")

        # Smartwatch
        elif kind == "watch":
            rect(-20, 5, 20, 155, "#C26B36")
            rect(-36, 43, 36, 114, "#475569")
            rect(-32, 47, 32, 110, "#172337")

            canvas.create_oval(
                center - 25, 53,
                center + 25, 103,
                outline="#4ADE80",
                width=4
            )

            canvas.create_text(
                center, 78,
                text="10:30",
                fill=WHITE,
                font=("Segoe UI", 12, "bold")
            )

        # Keyboard
        elif kind == "keyboard":
            rect(-108, 48, 108, 122, "#334155")
            rect(-104, 51, 104, 117, "#172337")

            colors = ["#A78BFA", "#38BDF8", "#F472B6"]

            for row in range(3):
                for col in range(11):
                    x = -98 + col * 18
                    y = 58 + row * 14

                    rect(
                        x, y, x + 14, y + 10,
                        colors[row]
                    )

            rect(-55, 103, 55, 112, "#38BDF8")

    canvas.bind("<Configure>", paint)


# ================= RESULTS HEADER =================

results_header = tk.Frame(body, bg=BG)
results_header.pack(
    fill="x",
    padx=24,
    pady=(10, 5)
)

title_label = tk.Label(
    results_header,
    text="Recommended for You",
    font=("Georgia", 23, "bold"),
    bg=BG,
    fg=TEXT
)
title_label.pack(side="left")

count_label = tk.Label(
    results_header,
    text="",
    font=("Segoe UI", 11),
    bg=BG,
    fg=MUTED
)
count_label.pack(side="right")

tk.Frame(
    body,
    bg="#D5DED7",
    height=1
).pack(fill="x", padx=24, pady=8)

product_grid = tk.Frame(body, bg=BG)
product_grid.pack(fill="x", padx=16, pady=5)


# ================= CART =================

def add_to_cart(product):
    cart.append(product)

    cart_button.config(
        text=f"Cart ({len(cart)})"
    )

    messagebox.showinfo(
        "Shopping Cart",
        product["name"] + " added to cart!"
    )


def show_cart():

    win = tk.Toplevel(root)
    win.title("Shopping Cart")
    win.geometry("460x420")
    win.configure(bg=WHITE)

    tk.Label(
        win,
        text="Your Shopping Cart",
        font=("Georgia", 20, "bold"),
        bg=DARK,
        fg=WHITE,
        pady=18
    ).pack(fill="x")

    listbox = tk.Listbox(
        win,
        font=("Segoe UI", 12),
        bg=BG,
        fg=TEXT,
        relief="flat"
    )
    listbox.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=15
    )

    total_label = tk.Label(
        win,
        font=("Segoe UI", 16, "bold"),
        bg=WHITE,
        fg=GREEN
    )
    total_label.pack(pady=8)

    def refresh():
        listbox.delete(0, tk.END)

        for p in cart:
            listbox.insert(
                tk.END,
                f"{p['name']}   Rs. {p['price']:,}"
            )

        total = sum(p["price"] for p in cart)

        total_label.config(
            text=f"Total: Rs. {total:,}"
        )

        cart_button.config(
            text=f"Cart ({len(cart)})"
        )

    def remove():
        selected = listbox.curselection()

        if selected:
            cart.pop(selected[0])
            refresh()

    make_button(
        win,
        "Remove Selected",
        remove,
        bg=GREEN
    ).pack(fill="x", padx=15, pady=12)

    refresh()


# ================= PRODUCT DETAILS =================

def show_details(product):

    win = tk.Toplevel(root)
    win.title(product["name"])
    win.geometry("420x410")
    win.configure(bg=WHITE)

    draw_product(win, product)

    tk.Label(
        win,
        text=product["name"],
        font=("Georgia", 20, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(pady=10)

    tk.Label(
        win,
        text=f"Rs. {product['price']:,}",
        font=("Segoe UI", 17, "bold"),
        bg=WHITE,
        fg=GREEN
    ).pack()

    tk.Label(
        win,
        text=f"Rating: {product['rating']} / 5",
        font=("Segoe UI", 11, "bold"),
        bg=WHITE,
        fg="#A16207"
    ).pack(pady=5)

    tk.Label(
        win,
        text=product["details"],
        font=("Segoe UI", 11),
        bg=WHITE,
        fg=MUTED,
        wraplength=370
    ).pack(pady=10)

    make_button(
        win,
        "Add to Cart",
        lambda: add_to_cart(product),
        bg=GOLD,
        fg=DARK
    ).pack(fill="x", padx=25, pady=5)

    make_button(
        win,
        "Close",
        win.destroy,
        bg=LIGHT_GREEN,
        fg=DARK
    ).pack(fill="x", padx=25)


# ================= SAVED PRODUCTS =================

def toggle_save(index):

    if index in saved:
        saved.remove(index)
    else:
        saved.add(index)

    render_products()


def show_saved():
    global saved_mode
    saved_mode = True
    render_products()


# ================= RECOMMENDATION LOGIC =================

def score(product):

    points = product["rating"]

    if product["interest"] == interest_var.get():
        points += 5

    return points


def discover():
    global saved_mode
    saved_mode = False
    render_products()


def render_products():

    query = search_var.get().strip().lower()
    budget_text = budget_var.get().strip()

    try:
        budget = float(budget_text) if budget_text else float("inf")

        if budget < 0 or budget != budget:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Budget",
            "Please enter a valid budget."
        )
        return

    # Clear old cards
    for widget in product_grid.winfo_children():
        widget.destroy()

    # Update category buttons
    for category, button in category_buttons.items():
        active = category == selected_category and not saved_mode

        button.config(
            bg=GREEN if active else WHITE,
            fg=WHITE if active else TEXT
        )

    matches = []

    for index, product in enumerate(products):

        searchable = (
            product["name"] + " " +
            product["category"] + " " +
            product["details"] + " " +
            product["interest"]
        ).lower()

        if saved_mode:
            if index in saved:
                matches.append((index, product))

        elif (
            query in searchable
            and product["price"] <= budget
            and (
                selected_category == "All"
                or product["category"] == selected_category
            )
        ):
            matches.append((index, product))

    # Personalize product order
    matches.sort(
        key=lambda item: score(item[1]),
        reverse=True
    )

    title_label.config(
        text="Saved Products" if saved_mode
        else "Recommended for You"
    )

    count_label.config(
        text=f"{len(matches)} products found"
    )

    if not matches:
        tk.Label(
            product_grid,
            text="No products found. Try another search or budget.",
            font=("Segoe UI", 14),
            bg=BG,
            fg=MUTED
        ).pack(pady=30)
        return

    # Create product cards
    for position, (index, product) in enumerate(matches):

        card = tk.Frame(
            product_grid,
            bg=WHITE,
            highlightbackground="#D4DDD6",
            highlightthickness=1
        )

        card.grid(
            row=position // 3,
            column=position % 3,
            padx=8,
            pady=10,
            sticky="nsew"
        )

        draw_product(card, product)

        info = tk.Frame(
            card,
            bg=WHITE,
            padx=14,
            pady=12
        )
        info.pack(fill="both", expand=True)

        # Category and rating
        meta = tk.Frame(info, bg=WHITE)
        meta.pack(fill="x")

        tk.Label(
            meta,
            text=product["category"].upper(),
            bg=LIGHT_GREEN,
            fg=GREEN,
            font=("Segoe UI", 9, "bold"),
            padx=7,
            pady=3
        ).pack(side="left")

        tk.Label(
            meta,
            text=f"★ {product['rating']}",
            bg=WHITE,
            fg="#A16207",
            font=("Segoe UI", 11, "bold")
        ).pack(side="right")

        # Name
        tk.Label(
            info,
            text=product["name"],
            bg=WHITE,
            fg=TEXT,
            font=("Segoe UI", 17, "bold")
        ).pack(anchor="w", pady=(10, 3))

        # Details
        tk.Label(
            info,
            text=product["details"],
            bg=WHITE,
            fg=MUTED,
            font=("Segoe UI", 11),
            wraplength=270,
            justify="left"
        ).pack(anchor="w")

        # Price
        tk.Label(
            info,
            text=f"Rs. {product['price']:,}",
            bg=WHITE,
            fg=GREEN,
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", pady=8)

        # Recommendation reason
        reason = (
            "Matches your interest"
            if interest_var.get() == product["interest"]
            else "Available in catalog"
        )

        tk.Label(
            info,
            text=reason,
            bg=WHITE,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        actions = tk.Frame(info, bg=WHITE)
        actions.pack(fill="x", pady=(10, 0))

        make_button(
            actions,
            "Add to Cart",
            lambda p=product: add_to_cart(p),
            bg=GOLD,
            fg=DARK
        ).pack(side="left", fill="x", expand=True)

        make_button(
            actions,
            "Details",
            lambda p=product: show_details(p),
            bg=LIGHT_GREEN,
            fg=GREEN
        ).pack(side="left", padx=5)

        make_button(
            actions,
            "Saved" if index in saved else "Save",
            lambda i=index: toggle_save(i),
            bg=LIGHT_GREEN,
            fg=GREEN
        ).pack(side="left")

    for column in range(3):
        product_grid.columnconfigure(
            column,
            weight=1,
            uniform="cards"
        )


# ================= EXTRA CONTROLS =================

def reset():
    global selected_category, saved_mode

    search_var.set("")
    budget_var.set("")
    interest_var.set("All")
    selected_category = "All"
    saved_mode = False

    render_products()


controls = tk.Frame(body, bg=BG)
controls.pack(fill="x", padx=24, pady=8)

make_button(
    controls,
    "Saved Products",
    show_saved,
    bg=LIGHT_GREEN,
    fg=GREEN
).pack(side="left")

make_button(
    controls,
    "Reset Filters",
    reset,
    bg=WHITE,
    fg=TEXT
).pack(side="left", padx=8)


# ================= FOOTER =================

tk.Label(
    body,
    text="LUMA MARKET  |  Personalized Shopping  |  Demo Catalog",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 10)
).pack(pady=20)


# ================= KEYBOARD AND SCROLL =================

root.bind("<Return>", lambda e: discover())


def mouse_scroll(event):
    scroll_canvas.yview_scroll(
        -1 if event.delta > 0 else 1,
        "units"
    )


root.bind("<MouseWheel>", mouse_scroll)

root.bind(
    "<Button-4>",
    lambda e: scroll_canvas.yview_scroll(-1, "units")
)

root.bind(
    "<Button-5>",
    lambda e: scroll_canvas.yview_scroll(1, "units")
)


# ================= START =================

render_products()
root.mainloop()