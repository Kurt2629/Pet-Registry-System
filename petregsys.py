import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta


def format_contact(text):
    digits = "".join(ch for ch in (text or "") if ch.isdigit())[:11]
    if len(digits) <= 4:
        return digits
    if len(digits) <= 7:
        return f"{digits[:4]}-{digits[4:]}"
    return f"{digits[:4]}-{digits[4:7]}-{digits[7:]}"


class Owner:
    def __init__(self, owner_id, name, address, contact_number):
        self._owner_id = owner_id
        self.set_name(name)
        self.set_address(address)
        self.set_contact_number(contact_number)

    def get_owner_id(self):
        return self._owner_id

    def get_name(self):
        return self._name

    def set_name(self, value):
        value = (value or "").strip()
        if not value:
            raise ValueError("Owner name is required.")
        self._name = value

    def get_address(self):
        return self._address

    def set_address(self, value):
        value = (value or "").strip()
        if not value:
            raise ValueError("Address is required.")
        self._address = value

    def get_contact_number(self):
        return self._contact_number

    def set_contact_number(self, value):
        value = (value or "").strip()
        digits = "".join(ch for ch in value if ch not in "-+() ")
        if not digits.isdigit() or len(digits) != 11 or not digits.startswith("09"):
            raise ValueError("Contact number must be an 11-digit mobile number "
                             "starting with 09, e.g. 0917-123-4567.")
        self._contact_number = format_contact(digits)

    def show_info(self):
        return (f"Owner #{self.get_owner_id()}: {self.get_name()}\n"
                f"Address: {self.get_address()}\n"
                f"Contact: {self.get_contact_number()}")

    def __str__(self):
        return self.get_name()


class Pet(ABC):
    SEXES = ("Male", "Female")

    def __init__(self, pet_id, name, breed, sex, color, owner_id):
        self._pet_id = pet_id
        self.set_name(name)
        self.set_breed(breed)
        self.set_sex(sex)
        self.set_color(color)
        self.set_owner_id(owner_id)

    def get_pet_id(self):
        return self._pet_id

    def get_name(self):
        return self._name

    def set_name(self, value):
        value = (value or "").strip()
        if not value:
            raise ValueError("Pet name is required.")
        self._name = value

    def get_breed(self):
        return self._breed

    def set_breed(self, value):
        value = (value or "").strip()
        if not value:
            raise ValueError("Breed is required.")
        self._breed = value

    def get_sex(self):
        return self._sex

    def set_sex(self, value):
        if value not in self.SEXES:
            raise ValueError("Sex must be Male or Female.")
        self._sex = value

    def get_color(self):
        return self._color

    def set_color(self, value):
        value = (value or "").strip()
        if not value:
            raise ValueError("Color is required.")
        self._color = value

    def get_owner_id(self):
        return self._owner_id

    def set_owner_id(self, value):
        if value is None:
            raise ValueError("Please select an owner.")
        self._owner_id = value

    @abstractmethod
    def get_species(self):
        pass

    @abstractmethod
    def show_info(self):
        pass

    def __str__(self):
        return f"{self.get_name()} ({self.get_pet_id()})"


class Dog(Pet):
    BREEDS = ("Aspin", "Shih Tzu", "Labrador", "Golden Retriever",
              "Pomeranian", "Siberian Husky", "Chihuahua", "Poodle",
              "Beagle", "Others")

    def get_species(self):
        return "Dog"

    def show_info(self):
        return (f"[DOG] {self.get_name()} ({self.get_pet_id()})\n"
                f"Breed: {self.get_breed()} | Sex: {self.get_sex()} | "
                f"Color: {self.get_color()}")


class Cat(Pet):
    BREEDS = ("Puspin", "Persian", "Siamese", "Maine Coon", "Ragdoll",
              "British Shorthair", "Bengal", "Others")

    def get_species(self):
        return "Cat"

    def show_info(self):
        return (f"[CAT] {self.get_name()} ({self.get_pet_id()})\n"
                f"Breed: {self.get_breed()} | Sex: {self.get_sex()} | "
                f"Coat: {self.get_color()}")


class BarangayStaff:
    def __init__(self, staff_id, name, username, password):
        self._staff_id = staff_id
        self._name = name
        self._username = username
        self.__password = password

    def get_staff_id(self):
        return self._staff_id

    def get_name(self):
        return self._name

    def get_username(self):
        return self._username

    def check_password(self, password):
        return self.__password == password

    def show_info(self):
        return (f"Staff #{self.get_staff_id()}: {self.get_name()} "
                f"(@{self.get_username()})")


class Registration:
    VALIDITY_OPTIONS = {"1 year": 1, "2 years": 2, "3 years": 3}

    def __init__(self, registration_id, pet_id, owner_id,
                 date_registered, valid_years=1):
        self._registration_id = registration_id
        self._pet_id = pet_id
        self._owner_id = owner_id
        if not isinstance(date_registered, date):
            raise ValueError("Invalid registration date.")
        self._date_registered = date_registered
        if valid_years not in self.VALIDITY_OPTIONS.values():
            raise ValueError("Invalid validity period.")
        self._valid_years = valid_years

    def get_registration_id(self):
        return self._registration_id

    def get_pet_id(self):
        return self._pet_id

    def get_owner_id(self):
        return self._owner_id

    def get_date_registered(self):
        return self._date_registered

    def get_valid_years(self):
        return self._valid_years

    def get_valid_until(self):
        d = self._date_registered
        year = d.year + self._valid_years
        try:
            return d.replace(year=year)
        except ValueError:
            return d.replace(year=year, day=28)

    def is_expired(self, today=None):
        return (today or date.today()) > self.get_valid_until()

    def get_status(self):
        return "Expired" if self.is_expired() else "Active"

    def show_info(self):
        return (f"Registration {self.get_registration_id()}: pet {self.get_pet_id()}, "
                f"{self.get_date_registered()} to {self.get_valid_until()} "
                f"({self.get_status()})")


class Database:
    PET_CLASSES = {"Dog": Dog, "Cat": Cat}

    def __init__(self, load_sample_data=True):
        self.connection = None
        self.__staff = []
        self.__owners = []
        self.__pets = []
        self.__registrations = []
        self.__next_owner = 1
        self.__next_pet = 1
        self.__next_reg = 1

        self.__staff.append(BarangayStaff(1, "Administrator", "admin", "admin123"))
        if load_sample_data:
            self._load_sample_data()

    def authenticate(self, username, password):
        for staff in self.__staff:
            if staff.get_username() == username and staff.check_password(password):
                return staff
        return None

    def add_owner(self, name, address, contact_number):
        owner = Owner(self.__next_owner, name, address, contact_number)
        self.__owners.append(owner)
        self.__next_owner += 1
        return owner

    def get_owner(self, owner_id):
        return next((o for o in self.__owners if o.get_owner_id() == owner_id), None)

    def get_owners(self):
        return sorted(self.__owners, key=lambda o: o.get_name().lower())

    def update_owner(self, owner_id, name, address, contact_number):
        owner = self._require_owner(owner_id)
        Owner(owner_id, name, address, contact_number)
        owner.set_name(name)
        owner.set_address(address)
        owner.set_contact_number(contact_number)
        return owner

    def delete_owner(self, owner_id):
        owner = self._require_owner(owner_id)
        if self.get_pets_of_owner(owner_id):
            raise ValueError(f"{owner.get_name()} still has registered pets. "
                             "Delete or transfer the pets first.")
        self.__owners.remove(owner)
        self.__registrations = [r for r in self.__registrations
                                if r.get_owner_id() != owner_id]

    def search_owner(self, keyword):
        k = (keyword or "").strip().lower()
        if not k:
            return self.get_owners()
        return [o for o in self.get_owners()
                if k in o.get_name().lower() or k in o.get_address().lower()
                or k in o.get_contact_number().lower() or k == str(o.get_owner_id())]

    def next_pet_id(self):
        return f"PET-{self.__next_pet:04d}"

    def register_pet(self, species, name, breed, sex, color, owner_id):
        cls = self._pet_class(species)
        self._require_owner(owner_id)
        pet = cls(self.next_pet_id(), name, breed, sex, color, owner_id)
        self.__pets.append(pet)
        self.__next_pet += 1
        return pet

    def get_pet(self, pet_id):
        return next((p for p in self.__pets if p.get_pet_id() == pet_id), None)

    def get_pets(self):
        return list(self.__pets)

    def get_pets_of_owner(self, owner_id):
        return [p for p in self.__pets if p.get_owner_id() == owner_id]

    def update_pet(self, pet_id, species, name, breed, sex, color, owner_id):
        old = self.get_pet(pet_id)
        if old is None:
            raise ValueError("Pet not found.")
        self._require_owner(owner_id)
        cls = self._pet_class(species)
        new = cls(pet_id, name, breed, sex, color, owner_id)
        self.__pets[self.__pets.index(old)] = new
        return new

    def delete_pet(self, pet_id):
        pet = self.get_pet(pet_id)
        if pet is None:
            raise ValueError("Pet not found.")
        self.__pets.remove(pet)
        self.__registrations = [r for r in self.__registrations
                                if r.get_pet_id() != pet_id]

    def search_pet(self, keyword):
        k = (keyword or "").strip().lower()
        if not k:
            return self.get_pets()
        result = []
        for p in self.__pets:
            owner = self.get_owner(p.get_owner_id())
            fields = (p.get_name(), p.get_pet_id(), p.get_breed(), p.get_color(), p.get_species(),
                      owner.get_name() if owner else "")
            if any(k in f.lower() for f in fields):
                result.append(p)
        return result

    def next_registration_id(self, year=None):
        return f"PR-{year or date.today().year}-{self.__next_reg:04d}"

    def add_registration(self, pet_id, owner_id, date_registered, valid_years):
        pet = self.get_pet(pet_id)
        if pet is None:
            raise ValueError("Please select a pet.")
        if pet.get_owner_id() != owner_id:
            raise ValueError("That pet does not belong to the selected owner.")
        current = self.get_latest_registration(pet_id)
        if current and not current.is_expired(date_registered):
            raise ValueError(f"{pet.get_name()} already has an active registration "
                             f"valid until {current.get_valid_until()}.")
        reg = Registration(self.next_registration_id(date_registered.year),
                           pet_id, owner_id, date_registered, valid_years)
        self.__registrations.append(reg)
        self.__next_reg += 1
        return reg

    def get_registrations(self):
        return sorted(self.__registrations,
                      key=lambda r: (r.get_date_registered(), r.get_registration_id()),
                      reverse=True)

    def get_latest_registration(self, pet_id):
        regs = [r for r in self.__registrations if r.get_pet_id() == pet_id]
        return max(regs, key=lambda r: r.get_date_registered()) if regs else None

    def delete_registration(self, registration_id):
        reg = next((r for r in self.__registrations
                    if r.get_registration_id() == registration_id), None)
        if reg is None:
            raise ValueError("Registration not found.")
        self.__registrations.remove(reg)

    def pet_status(self, pet_id):
        reg = self.get_latest_registration(pet_id)
        return reg.get_status() if reg else "Unregistered"

    def count_pets(self):
        return len(self.__pets)

    def count_owners(self):
        return len(self.__owners)

    def count_registered(self):
        return self.count_pets() - self.count_unregistered()

    def count_unregistered(self):
        return sum(1 for p in self.__pets if self.pet_status(p.get_pet_id()) == "Unregistered")

    def count_expired(self):
        return sum(1 for p in self.__pets if self.pet_status(p.get_pet_id()) == "Expired")

    def pets_by_breed(self, top=4):
        counts = {}
        for p in self.__pets:
            counts[p.get_breed()] = counts.get(p.get_breed(), 0) + 1
        ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
        if len(ranked) > top:
            others = sum(c for _, c in ranked[top - 1:])
            ranked = ranked[:top - 1] + [("Others", others)]
        return ranked

    def _pet_class(self, species):
        if species not in self.PET_CLASSES:
            raise ValueError("Species must be Dog or Cat.")
        return self.PET_CLASSES[species]

    def _require_owner(self, owner_id):
        owner = self.get_owner(owner_id)
        if owner is None:
            raise ValueError("Please select a valid owner.")
        return owner

    def _load_sample_data(self):
        owners = [
            ("Juan Dela Cruz", "Brgy. 75 Marasbaras, Tacloban City", "0912-345-6789"),
            ("Maria Santos", "Brgy. 62 Sagkahan, Tacloban City", "0917-123-4567"),
            ("Pedro Reyes", "Brgy. 91 Abucay, Tacloban City", "0905-222-3344"),
            ("Ana Lopez", "Brgy. 37 Calvary Hill, Tacloban City", "0926-777-8899"),
            ("Jose Ramos", "Brgy. 75 Marasbaras, Tacloban City", "0998-111-2233"),
        ]
        o = [self.add_owner(*row) for row in owners]
        pets = [
            ("Dog", "Bantay", "Aspin", "Male", "Brown", o[0]),
            ("Dog", "Browny", "Shih Tzu", "Female", "Brown/White", o[1]),
            ("Dog", "Choco", "Labrador", "Male", "Chocolate", o[2]),
            ("Dog", "Kiko", "Pomeranian", "Male", "Orange", o[3]),
            ("Cat", "Mingming", "Puspin", "Female", "Orange Tabby", o[4]),
            ("Dog", "Luna", "Aspin", "Female", "Black", o[1]),
            ("Cat", "Snow", "Persian", "Female", "White", o[4]),
            ("Dog", "Buddy", "Golden Retriever", "Male", "Golden", o[4]),
        ]
        p = [self.register_pet(s, n, b, sx, c, ow.get_owner_id())
             for s, n, b, sx, c, ow in pets]
        today = date.today()
        regs = [(p[0], 400, 1), (p[1], 50, 1), (p[2], 30, 2), (p[3], 20, 1),
                (p[4], 10, 1), (p[5], 800, 2), (p[6], 3, 3)]
        for pet, days_ago, years in regs:
            self.add_registration(pet.get_pet_id(), pet.get_owner_id(),
                                  today - timedelta(days=days_ago), years)


TEAL = "#177E6E"
TEAL_DARK = "#11665A"
TEAL_LIGHT = "#DDF0EC"
ORANGE = "#F08A24"
ORANGE_DARK = "#D9761A"
ORANGE_LIGHT = "#FDE9D4"
RED = "#C0392B"
RED_LIGHT = "#FBE3E1"
GREEN = "#1E8E4E"
GREEN_LIGHT = "#DFF3E7"
BG = "#F8F5EF"
CARD = "#FFFFFF"
BORDER = "#E6E0D6"
TEXT = "#222222"
MUTED = "#7A7A7A"
FIELD_RO = "#F0EEE8"

FONT = "Segoe UI"
BAR_COLORS = [TEAL, ORANGE, "#5B8BC9", "#9B6BB3", "#C9A227"]

STATUS_STYLE = {
    "Active": (GREEN_LIGHT, GREEN),
    "Expired": (RED_LIGHT, RED),
    "Unregistered": ("#EEEEEE", MUTED),
}


class FlatButton(tk.Label):

    def __init__(self, parent, text, command=None, bg=TEAL, fg="white",
                 hover=None, outline=None, font=None, padx=16, pady=7, **kw):
        super().__init__(parent, text=text, bg=bg, fg=fg, cursor="hand2",
                         font=font or (FONT, 10, "bold"),
                         padx=padx, pady=pady, **kw)
        self.command = command
        self._bg = bg
        self._hover = hover or bg
        if outline:
            self.config(highlightthickness=1, highlightbackground=outline,
                        highlightcolor=outline)
        self.bind("<Enter>", lambda e: self.config(bg=self._hover))
        self.bind("<Leave>", lambda e: self.config(bg=self._bg))
        self.bind("<ButtonRelease-1>", self._click)

    def _click(self, event):
        if self.command:
            self.command()

    def set_colors(self, bg, fg, hover=None):
        self._bg, self._hover = bg, hover or bg
        self.config(bg=bg, fg=fg)


def card(parent, **kw):
    return tk.Frame(parent, bg=CARD, highlightthickness=1,
                    highlightbackground=BORDER, **kw)


def label(parent, text="", size=10, bold=False, fg=TEXT, bg=CARD, **kw):
    return tk.Label(parent, text=text, bg=bg, fg=fg,
                    font=(FONT, size, "bold" if bold else "normal"), **kw)


def field_label(parent, text, bg=CARD):
    return tk.Label(parent, text=text.upper(), bg=bg, fg=MUTED,
                    font=(FONT, 8, "bold"), anchor="w")


def badge(parent, status, text=None):
    light, dark = STATUS_STYLE.get(status, STATUS_STYLE["Unregistered"])
    return tk.Label(parent, text=text or status, bg=light, fg=dark,
                    font=(FONT, 8, "bold"), padx=8, pady=2)


def draw_paw(canvas, cx, cy, r, color):
    pad = r * 0.62
    canvas.create_oval(cx - pad, cy - pad * 0.2, cx + pad, cy + pad * 1.05,
                       fill=color, outline="")
    toe = r * 0.24
    for dx, dy in ((-0.78, -0.30), (-0.30, -0.80), (0.30, -0.80), (0.78, -0.30)):
        x, y = cx + dx * r, cy + dy * r
        canvas.create_oval(x - toe, y - toe * 1.2, x + toe, y + toe * 1.2,
                           fill=color, outline="")


def paw_icon(parent, size=36, fg=TEAL, circle=TEAL_LIGHT, bg=CARD):
    c = tk.Canvas(parent, width=size, height=size, bg=bg, highlightthickness=0)
    c.create_oval(1, 1, size - 1, size - 1, fill=circle, outline="")
    draw_paw(c, size / 2, size / 2, size * 0.28, fg)
    return c


def letter_icon(parent, letter, size=36, fg=ORANGE, circle=ORANGE_LIGHT, bg=CARD):
    c = tk.Canvas(parent, width=size, height=size, bg=bg, highlightthickness=0)
    c.create_oval(1, 1, size - 1, size - 1, fill=circle, outline="")
    c.create_text(size / 2, size / 2, text=(letter or "?")[:1].upper(),
                  fill=fg, font=(FONT, int(size * 0.38), "bold"))
    return c


def contact_entry(entry, var):
    def reformat(event=None):
        new = format_contact(var.get())
        if new != var.get():
            var.set(new)
            entry.icursor("end")
    entry.bind("<KeyRelease>", reformat)
    entry.bind("<FocusOut>", reformat)
    return entry


def fmt_date(d):
    return d.strftime("%Y-%m-%d")


def short_date(d):
    return f"{d:%b} {d.day}, {d.year}"


class PetRegistrySystem(tk.Tk):

    def __init__(self, db=None):
        super().__init__()
        self.db = db or Database()
        self.current_staff = None
        self.title("Pet Registry System")
        self.configure(bg=BG)
        self._setup_styles()
        self.login_page()

    def _setup_styles(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure("Treeview", background=CARD, fieldbackground=CARD,
                    foreground=TEXT, rowheight=30, borderwidth=0,
                    font=(FONT, 10))
        s.configure("Treeview.Heading", background=CARD, foreground=MUTED,
                    font=(FONT, 8, "bold"), borderwidth=0, relief="flat",
                    padding=(4, 6))
        s.map("Treeview.Heading", background=[("active", CARD)])
        s.map("Treeview", background=[("selected", TEAL_LIGHT)],
              foreground=[("selected", TEXT)])
        s.configure("TEntry", fieldbackground=CARD, bordercolor=BORDER,
                    lightcolor=BORDER, darkcolor=BORDER, padding=6)
        s.map("TEntry", bordercolor=[("focus", TEAL)],
              fieldbackground=[("readonly", FIELD_RO)])
        s.configure("TCombobox", fieldbackground=CARD, background=CARD,
                    bordercolor=BORDER, lightcolor=BORDER, darkcolor=BORDER,
                    arrowcolor=MUTED, padding=5)
        s.map("TCombobox", fieldbackground=[("readonly", CARD)],
              bordercolor=[("focus", TEAL)])
        s.configure("Vertical.TScrollbar", background=BG, troughcolor=CARD,
                    bordercolor=CARD, arrowcolor=MUTED)
        self.option_add("*TCombobox*Listbox.font", (FONT, 10))
        self.option_add("*TCombobox*Listbox.selectBackground", TEAL)

    def _fit_window(self):
        self.update_idletasks()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        w, h = min(1220, sw - 20), min(800, sh - 90)
        self.minsize(min(900, w), min(560, h))
        self.geometry(f"{w}x{h}+{max(0, (sw - w) // 2)}+{max(0, (sh - h) // 2 - 30)}")
        if w < 1220 or h < 800:
            try:
                self.state("zoomed")
            except tk.TclError:
                try:
                    self.attributes("-zoomed", True)
                except tk.TclError:
                    pass

    def _clear(self):
        for w in self.winfo_children():
            w.destroy()

    def _owner_choices(self):
        mapping = {f"{o.get_name()} (#{o.get_owner_id()})": o.get_owner_id()
                   for o in self.db.get_owners()}
        return list(mapping), mapping

    @staticmethod
    def _owner_label(owner):
        return f"{owner.get_name()} (#{owner.get_owner_id()})" if owner else ""

    def _make_tree(self, parent, columns, height=10):
        frame = tk.Frame(parent, bg=CARD)
        tree = ttk.Treeview(frame, columns=[c[0] for c in columns],
                            show="headings", height=height, selectmode="browse")
        for key, head, width, anchor in columns:
            tree.heading(key, text=head.upper(), anchor=anchor)
            tree.column(key, width=width, anchor=anchor, stretch=True)
        sb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        for status, (_, fg) in STATUS_STYLE.items():
            tree.tag_configure(status, foreground=fg if status != "Active" else TEXT)
        return frame, tree

    def _search_box(self, parent, var, placeholder):
        box = tk.Frame(parent, bg=BG, highlightthickness=1,
                       highlightbackground=BORDER)
        c = tk.Canvas(box, width=22, height=22, bg=BG, highlightthickness=0)
        c.create_oval(4, 4, 14, 14, outline=MUTED, width=2)
        c.create_line(13, 13, 19, 19, fill=MUTED, width=2)
        c.pack(side="left", padx=(10, 2))
        entry = tk.Entry(box, textvariable=var, bd=0, bg=BG, fg=TEXT,
                         font=(FONT, 10), insertbackground=TEXT)
        entry.pack(side="left", fill="x", expand=True, ipady=7, padx=(2, 10))
        hint = tk.Label(box, text=placeholder, bg=BG, fg=MUTED, font=(FONT, 10))

        def update_hint(*_):
            if var.get():
                hint.place_forget()
            else:
                hint.place(in_=entry, x=0, rely=0.5, anchor="w")
        hint.bind("<Button-1>", lambda e: entry.focus_set())
        var.trace_add("write", update_hint)
        update_hint()
        return box

    def _page_header(self, parent, title, button_text=None, command=None,
                     right_text=None):
        head = tk.Frame(parent, bg=BG)
        head.pack(fill="x", pady=(0, 14))
        label(head, title, 20, True, bg=BG).pack(side="left")
        if button_text:
            FlatButton(head, button_text, command, bg=ORANGE, hover=ORANGE_DARK,
                       font=(FONT, 11, "bold"), padx=20, pady=9).pack(side="right")
        if right_text:
            label(head, right_text, 10, fg=MUTED, bg=BG).pack(side="right")
        return head

    def _shell(self, active):
        self._clear()
        nav = tk.Frame(self, bg=CARD, highlightthickness=1,
                       highlightbackground=BORDER)
        nav.pack(fill="x")

        logo = tk.Frame(nav, bg=CARD)
        logo.pack(side="left", padx=(24, 40), pady=10)
        paw_icon(logo, 34, fg="white", circle=TEAL).pack(side="left")
        label(logo, "Pet Registry", 15, True, fg=TEAL).pack(side="left", padx=8)

        pages = [("Dashboard", self.dashboard_page), ("Pets", self.pet_page),
                 ("Owners", self.owner_page),
                 ("Registrations", self.registration_page)]
        for name, cmd in pages:
            on = name == active
            FlatButton(nav, name, cmd,
                       bg=TEAL if on else CARD, fg="white" if on else MUTED,
                       hover=TEAL_DARK if on else TEAL_LIGHT,
                       font=(FONT, 11, "bold" if on else "normal"),
                       padx=18, pady=6).pack(side="left", padx=4)

        FlatButton(nav, "Logout", self._logout, bg=CARD, fg=MUTED,
                   hover=BG, font=(FONT, 10)).pack(side="right", padx=(4, 20))
        staff = self.current_staff
        label(nav, staff.get_username().capitalize(), 11, True).pack(side="right")
        letter_icon(nav, staff.get_name(), 30).pack(side="right", padx=8)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=28, pady=18)
        return body

    def _logout(self):
        if messagebox.askyesno("Logout", "Do you want to log out?"):
            self.current_staff = None
            self.login_page()

    def _quick_form(self, title, message, fields):
        win = tk.Toplevel(self)
        win.title(title)
        win.configure(bg=CARD)
        win.resizable(False, False)
        win.transient(self)
        box = tk.Frame(win, bg=CARD)
        box.pack(fill="both", expand=True, padx=22, pady=18)
        label(box, title, 13, True).pack(anchor="w")
        label(box, message, 9, fg=MUTED, justify="left").pack(anchor="w", pady=(2, 10))

        vars_ = {}
        for key, text, options, default in fields:
            vars_[key] = tk.StringVar(value=default)
            field_label(box, text).pack(fill="x")
            if options is None:
                w = ttk.Entry(box, textvariable=vars_[key], font=(FONT, 10), width=34)
                if key == "contact":
                    contact_entry(w, vars_[key])
            else:
                ro = key in ("species", "sex")
                w = ttk.Combobox(box, textvariable=vars_[key], values=options,
                                 state="readonly" if ro else "normal",
                                 font=(FONT, 10), width=32)
            w.pack(fill="x", pady=(2, 8))

        if "species" in vars_ and "breed" in vars_:
            breed_cb = [c for c in box.winfo_children()
                        if isinstance(c, ttk.Combobox)][1]

            def species_changed(*_):
                cls = Dog if vars_["species"].get() == "Dog" else Cat
                breed_cb["values"] = list(cls.BREEDS)
            vars_["species"].trace_add("write", species_changed)

        result = {}

        def ok(event=None):
            result.update({k: var.get() for k, var in vars_.items()})
            win.destroy()

        btns = tk.Frame(box, bg=CARD)
        btns.pack(fill="x", pady=(6, 0))
        FlatButton(btns, "Save", ok, bg=ORANGE, hover=ORANGE_DARK, pady=8).pack(
            side="left", fill="x", expand=True)
        FlatButton(btns, "Cancel", win.destroy, bg=CARD, fg=TEAL, hover=TEAL_LIGHT,
                   outline=TEAL, pady=7).pack(side="left", fill="x", expand=True,
                                              padx=(8, 0))
        win.bind("<Return>", ok)
        win.bind("<Escape>", lambda e: win.destroy())
        try:
            win.wait_visibility()
            win.grab_set()
        except tk.TclError:
            pass
        self.wait_window(win)
        return result or None

    def login_page(self):
        self._clear()
        self.minsize(460, 380)
        self.geometry("460x380")
        self.resizable(False, False)

        box = tk.Frame(self, bg=BG, highlightthickness=1,
                       highlightbackground=BORDER)
        box.pack(fill="both", expand=True)

        head = tk.Frame(box, bg=TEAL)
        head.pack(fill="x")
        tk.Label(head, text="Pet Registry System", bg=TEAL, fg="white",
                 font=(FONT, 17, "bold"), anchor="w").pack(fill="x", padx=20, pady=14)

        form = tk.Frame(box, bg=BG)
        form.pack(fill="both", expand=True, padx=36, pady=14)
        label(form, "Please log in to continue", 11, fg=MUTED, bg=BG).pack(pady=(4, 10))

        user_var, pass_var = tk.StringVar(), tk.StringVar()
        label(form, "Username", 11, bg=BG, anchor="w").pack(fill="x")
        user_entry = ttk.Entry(form, textvariable=user_var, font=(FONT, 11))
        user_entry.pack(fill="x", pady=(2, 10))
        label(form, "Password", 11, bg=BG, anchor="w").pack(fill="x")
        pass_entry = ttk.Entry(form, textvariable=pass_var, show="•",
                               font=(FONT, 11))
        pass_entry.pack(fill="x", pady=(2, 4))

        def do_login(event=None):
            staff = self.db.authenticate(user_var.get().strip(), pass_var.get())
            if staff is None:
                messagebox.showerror("Login failed",
                                     "Incorrect username or password.")
                pass_var.set("")
                pass_entry.focus_set()
                return
            self.current_staff = staff
            self.resizable(True, True)
            self._fit_window()
            self.dashboard_page()

        btns = tk.Frame(form, bg=BG)
        btns.pack(pady=(14, 0))
        FlatButton(btns, "Login", do_login, bg=ORANGE, hover=ORANGE_DARK,
                   font=(FONT, 11), padx=34, pady=8).pack(side="left", padx=6)
        FlatButton(btns, "Exit", self.destroy, bg="#EFE8DD", fg=TEXT,
                   hover="#E4DBCD", outline=BORDER, font=(FONT, 11),
                   padx=38, pady=8).pack(side="left", padx=6)
        label(form, "Demo account: admin / admin123", 8, fg=MUTED, bg=BG).pack(pady=(10, 0))

        self.bind("<Return>", do_login)
        user_entry.focus_set()

    def dashboard_page(self):
        self.unbind("<Return>")
        body = self._shell("Dashboard")
        t = date.today()
        self._page_header(body, "Dashboard",
                          right_text=f"{t:%A}, {t:%B} {t.day}, {t.year}")

        stats = tk.Frame(body, bg=BG)
        stats.pack(fill="x")
        items = [
            (self.db.count_registered(), "Registered Pets", "paw", TEAL, TEAL_LIGHT),
            (self.db.count_owners(), "Pet Owners", "person", ORANGE, ORANGE_LIGHT),
            (self.db.count_expired(), "Expired Registrations", "!", RED, RED_LIGHT),
            (self.db.count_unregistered(), "Unregistered Pets", "?", MUTED, "#EEEEEE"),
        ]
        for i, (num, text, icon, fg, light) in enumerate(items):
            stats.columnconfigure(i, weight=1, uniform="stat")
            c = card(stats)
            c.grid(row=0, column=i, sticky="ew", padx=(0 if i == 0 else 10, 0))
            ic = tk.Canvas(c, width=56, height=56, bg=CARD, highlightthickness=0)
            ic.create_oval(2, 2, 54, 54, fill=light, outline="")
            if icon == "paw":
                draw_paw(ic, 28, 29, 15, fg)
            elif icon == "person":
                ic.create_oval(21, 13, 35, 27, fill=fg, outline="")
                ic.create_arc(14, 28, 42, 54, start=0, extent=180, fill=fg, outline="")
            else:
                ic.create_text(28, 28, text=icon, fill=fg, font=(FONT, 20, "bold"))
            ic.pack(side="left", padx=(22, 16), pady=18)
            txt = tk.Frame(c, bg=CARD)
            txt.pack(side="left")
            label(txt, str(num), 24, True, anchor="w").pack(anchor="w")
            label(txt, text, 10, fg=MUTED).pack(anchor="w")

        bottom = tk.Frame(body, bg=BG)
        bottom.pack(fill="both", expand=True, pady=(16, 0))
        bottom.columnconfigure(0, weight=3)
        bottom.columnconfigure(1, weight=2)
        bottom.rowconfigure(0, weight=1)

        recent = card(bottom)
        recent.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        label(recent, "Recent Registrations", 13, True).pack(anchor="w", padx=22, pady=(16, 8))
        regs = self.db.get_registrations()[:5]
        if not regs:
            label(recent, "No registrations yet.", 10, fg=MUTED).pack(anchor="w", padx=22)
        for i, reg in enumerate(regs):
            pet = self.db.get_pet(reg.get_pet_id())
            owner = self.db.get_owner(reg.get_owner_id())
            if i:
                tk.Frame(recent, bg=BORDER, height=1).pack(fill="x", padx=22)
            row = tk.Frame(recent, bg=CARD)
            row.pack(fill="x", padx=22, pady=7)
            expired = reg.get_status() == "Expired"
            paw_icon(row, 40, fg=RED if expired else TEAL,
                     circle=RED_LIGHT if expired else TEAL_LIGHT).pack(side="left")
            a = tk.Frame(row, bg=CARD, width=250, height=42)
            a.pack(side="left", padx=12, fill="y")
            a.pack_propagate(False)
            label(a, pet.get_name(), 11, True, anchor="w").pack(anchor="w")
            label(a, f"{pet.get_pet_id()} • {pet.get_species()} • {pet.get_breed()}", 9,
                  fg=MUTED).pack(anchor="w")
            b = tk.Frame(row, bg=CARD)
            b.pack(side="left", padx=8)
            label(b, owner.get_name() if owner else "-", 11, anchor="w").pack(anchor="w")
            label(b, f"Registered {short_date(reg.get_date_registered())}", 9,
                  fg=MUTED).pack(anchor="w")
            badge(row, reg.get_status()).pack(side="right")

        breed = card(bottom)
        breed.grid(row=0, column=1, sticky="nsew")
        label(breed, "Pets by Breed", 13, True).pack(anchor="w", padx=22, pady=(16, 8))
        data = self.db.pets_by_breed(top=5)
        biggest = max((n for _, n in data), default=1)
        for i, (name, n) in enumerate(data):
            r = tk.Frame(breed, bg=CARD)
            r.pack(fill="x", padx=22, pady=(8, 0))
            label(r, name, 10, True).pack(side="left")
            label(r, str(n), 10, True, fg=MUTED).pack(side="right")
            track = tk.Frame(breed, bg="#EEEAE2", height=12)
            track.pack(fill="x", padx=22, pady=(4, 4))
            tk.Frame(track, bg=BAR_COLORS[i % len(BAR_COLORS)]).place(
                relx=0, rely=0, relheight=1, relwidth=n / biggest)
        if not data:
            label(breed, "No pets yet.", 10, fg=MUTED).pack(anchor="w", padx=22)

    def pet_page(self, owner_id=None):
        self.unbind("<Return>")
        body = self._shell("Pets")
        self._page_header(body, "Manage Pets")

        main = tk.Frame(body, bg=BG)
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=1)
        main.rowconfigure(0, weight=1)

        left = card(main)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        top = tk.Frame(left, bg=CARD)
        top.pack(fill="x", padx=18, pady=(18, 10))
        search_var = tk.StringVar()
        self._search_box(top, search_var, "Search pet, breed or owner...").pack(
            side="left", fill="x", expand=True, padx=(0, 12))

        filter_var = tk.StringVar(value="All")
        chips = {}
        for name in ("All", "Dogs", "Cats", "Male", "Female", "Expired"):
            chips[name] = FlatButton(top, name, lambda n=name: set_filter(n),
                                     font=(FONT, 9, "bold"), padx=10, pady=5)
            chips[name].pack(side="left", padx=2)

        cols = [("id", "Pet ID", 80, "w"), ("name", "Name", 110, "w"),
                ("species", "Type", 55, "w"), ("breed", "Breed", 120, "w"),
                ("sex", "Sex", 65, "w"), ("color", "Color", 95, "w"),
                ("owner", "Owner", 130, "w"), ("status", "Status", 90, "w")]
        tframe, tree = self._make_tree(left, cols, height=8)
        tframe.pack(fill="both", expand=True, padx=18)
        count_lbl = label(left, "", 9, fg=MUTED)
        count_lbl.pack(anchor="w", padx=18, pady=10)

        right = card(main, width=360)
        right.grid(row=0, column=1, sticky="ns")
        right.grid_propagate(False)
        right.pack_propagate(False)
        form = tk.Frame(right, bg=CARD)
        form.pack(fill="both", expand=True, padx=20, pady=16)

        label(form, "Pet Details", 13, True).pack(anchor="w")
        info = label(form, "New pet record", 9, fg=MUTED, justify="left",
                     anchor="w", wraplength=310)
        info.pack(anchor="w", fill="x", pady=(2, 8))

        v = {k: tk.StringVar() for k in
             ("id", "name", "species", "breed", "sex", "color", "owner")}

        field_label(form, "Pet ID (auto-generated)").pack(fill="x")
        ttk.Entry(form, textvariable=v["id"], state="readonly",
                  font=(FONT, 10)).pack(fill="x", pady=(2, 8))
        field_label(form, "Pet Name").pack(fill="x")
        ttk.Entry(form, textvariable=v["name"], font=(FONT, 10)).pack(fill="x", pady=(2, 8))

        row = tk.Frame(form, bg=CARD)
        row.pack(fill="x")
        row.columnconfigure(0, weight=1, uniform="r")
        row.columnconfigure(1, weight=1, uniform="r")
        field_label(row, "Type").grid(row=0, column=0, sticky="w")
        field_label(row, "Sex").grid(row=0, column=1, sticky="w", padx=(8, 0))
        species_cb = ttk.Combobox(row, textvariable=v["species"], state="readonly",
                                  values=["Dog", "Cat"], font=(FONT, 10))
        species_cb.grid(row=1, column=0, sticky="ew", pady=(2, 8))
        ttk.Combobox(row, textvariable=v["sex"], state="readonly",
                     values=list(Pet.SEXES), font=(FONT, 10)).grid(
            row=1, column=1, sticky="ew", padx=(8, 0), pady=(2, 8))

        row2 = tk.Frame(form, bg=CARD)
        row2.pack(fill="x")
        row2.columnconfigure(0, weight=1, uniform="r")
        row2.columnconfigure(1, weight=1, uniform="r")
        field_label(row2, "Breed").grid(row=0, column=0, sticky="w")
        field_label(row2, "Color").grid(row=0, column=1, sticky="w", padx=(8, 0))
        breed_cb = ttk.Combobox(row2, textvariable=v["breed"], font=(FONT, 10))
        breed_cb.grid(row=1, column=0, sticky="ew", pady=(2, 8))
        ttk.Entry(row2, textvariable=v["color"], font=(FONT, 10)).grid(
            row=1, column=1, sticky="ew", padx=(8, 0), pady=(2, 8))

        field_label(form, "Owner").pack(fill="x")
        owner_cb = ttk.Combobox(form, textvariable=v["owner"], state="readonly",
                                font=(FONT, 10))
        owner_cb.pack(fill="x", pady=(2, 8))

        btns = tk.Frame(form, bg=CARD)
        btns.pack(fill="x", pady=(8, 0))
        save_btn = FlatButton(btns, "Add", lambda: save(), bg=ORANGE,
                              hover=ORANGE_DARK, pady=9)
        save_btn.pack(side="left", fill="x", expand=True)
        FlatButton(btns, "Delete", lambda: delete(), bg=CARD, fg=RED,
                   hover=RED_LIGHT, outline=RED, pady=8).pack(
            side="left", fill="x", expand=True, padx=6)
        FlatButton(btns, "Clear", lambda: clear_form(), bg=CARD, fg=TEAL,
                   hover=TEAL_LIGHT, outline=TEAL, pady=8).pack(
            side="left", fill="x", expand=True)

        state = {"selected": None}

        def load_owner_choices():
            labels, mapping = self._owner_choices()
            owner_cb["values"] = labels
            return mapping

        owner_map = load_owner_choices()

        def on_species(*_):
            cls = Dog if v["species"].get() == "Dog" else Cat
            breed_cb["values"] = list(cls.BREEDS)
            if v["breed"].get() and v["breed"].get() not in cls.BREEDS:
                v["breed"].set("")
        species_cb.bind("<<ComboboxSelected>>", on_species)

        def set_filter(name):
            filter_var.set(name)
            refresh()

        def refresh():
            for name, chip in chips.items():
                if name == filter_var.get():
                    chip.set_colors(TEAL, "white", TEAL_DARK)
                    chip.config(highlightthickness=0)
                else:
                    chip.set_colors(CARD, MUTED, BG)
                    chip.config(highlightthickness=1, highlightbackground=BORDER)
            f = filter_var.get()
            pets = self.db.search_pet(search_var.get())
            if f == "Dogs":
                pets = [p for p in pets if p.get_species() == "Dog"]
            elif f == "Cats":
                pets = [p for p in pets if p.get_species() == "Cat"]
            elif f in ("Male", "Female"):
                pets = [p for p in pets if p.get_sex() == f]
            elif f == "Expired":
                pets = [p for p in pets if self.db.pet_status(p.get_pet_id()) == "Expired"]
            tree.delete(*tree.get_children())
            for p in pets:
                owner = self.db.get_owner(p.get_owner_id())
                status = self.db.pet_status(p.get_pet_id())
                tree.insert("", "end", iid=p.get_pet_id(), tags=(status,), values=(
                    p.get_pet_id(), p.get_name(), p.get_species(), p.get_breed(), p.get_sex(), p.get_color(),
                    owner.get_name() if owner else "-", status))
            count_lbl.config(text=f"Showing {len(pets)} of {self.db.count_pets()} pets")
            if state["selected"] and tree.exists(state["selected"]):
                tree.selection_set(state["selected"])

        def clear_form(preset_owner=None):
            state["selected"] = None
            tree.selection_remove(tree.selection())
            v["id"].set(self.db.next_pet_id())
            for k in ("name", "breed", "color"):
                v[k].set("")
            v["species"].set("Dog")
            v["sex"].set("Male")
            on_species()
            v["owner"].set(self._owner_label(self.db.get_owner(preset_owner))
                           if preset_owner else "")
            save_btn.config(text="Add")
            info.config(text="New pet record. Fill in the form and click Add.")

        def on_select(event=None):
            sel = tree.selection()
            if not sel:
                return
            pet = self.db.get_pet(sel[0])
            if pet is None:
                return
            state["selected"] = pet.get_pet_id()
            v["id"].set(pet.get_pet_id())
            v["name"].set(pet.get_name())
            v["species"].set(pet.get_species())
            on_species()
            v["breed"].set(pet.get_breed())
            v["sex"].set(pet.get_sex())
            v["color"].set(pet.get_color())
            v["owner"].set(self._owner_label(self.db.get_owner(pet.get_owner_id())))
            save_btn.config(text="Save")
            info.config(text=pet.show_info())

        def save():
            owner_id = owner_map.get(v["owner"].get())
            if owner_id is None:
                messagebox.showerror("Missing owner", "Please select an owner.")
                return
            args = (v["species"].get(), v["name"].get(), v["breed"].get(),
                    v["sex"].get(), v["color"].get(), owner_id)
            try:
                if state["selected"]:
                    pet = self.db.update_pet(state["selected"], *args)
                    messagebox.showinfo("Saved", f"{pet.get_name()} was updated.")
                    refresh()
                    on_select()
                else:
                    pet = self.db.register_pet(*args)
                    refresh()
                    if messagebox.askyesno(
                            "Pet added",
                            f"{pet.get_name()} was added as {pet.get_pet_id()}.\n\n"
                            "Do you want to register this pet now?"):
                        self.registration_page(owner_id=pet.get_owner_id(),
                                               pet_id=pet.get_pet_id())
                        return
                    clear_form()
            except ValueError as e:
                messagebox.showerror("Invalid input", str(e))

        def delete():
            if not state["selected"]:
                messagebox.showwarning("Delete", "Select a pet from the table first.")
                return
            pet = self.db.get_pet(state["selected"])
            if messagebox.askyesno("Delete pet",
                                   f"Delete {pet.get_name()} ({pet.get_pet_id()})?\n"
                                   "Its registration records will also be deleted."):
                self.db.delete_pet(pet.get_pet_id())
                clear_form()
                refresh()

        tree.bind("<<TreeviewSelect>>", on_select)
        search_var.trace_add("write", lambda *_: refresh())
        clear_form(owner_id)
        refresh()

    def owner_page(self, owner_id=None):
        self.unbind("<Return>")
        body = self._shell("Owners")
        self._page_header(body, "Manage Owners")

        main = tk.Frame(body, bg=BG)
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=1)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(0, weight=1)

        left = card(main)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        search_var = tk.StringVar()
        self._search_box(left, search_var, "Search owner, address or contact...").pack(
            fill="x", padx=18, pady=(18, 10))
        cols = [("id", "ID", 40, "w"), ("name", "Name", 130, "w"),
                ("address", "Address", 210, "w"),
                ("contact", "Contact No.", 110, "w"), ("pets", "Pets", 55, "center")]
        tframe, tree = self._make_tree(left, cols, height=8)
        tframe.pack(fill="both", expand=True, padx=18)
        count_lbl = label(left, "", 9, fg=MUTED)
        count_lbl.pack(anchor="w", padx=18, pady=10)

        right = card(main)
        right.grid(row=0, column=1, sticky="nsew")
        inner = tk.Frame(right, bg=CARD)
        inner.pack(fill="both", expand=True, padx=22, pady=16)

        head = tk.Frame(inner, bg=CARD)
        head.pack(fill="x")
        avatar_holder = tk.Frame(head, bg=CARD)
        avatar_holder.pack(side="left")
        title_box = tk.Frame(head, bg=CARD)
        title_box.pack(side="left", padx=14)
        name_lbl = label(title_box, "New Owner", 16, True)
        name_lbl.pack(anchor="w")
        id_lbl = label(title_box, "", 9, fg=MUTED)
        id_lbl.pack(anchor="w")
        tk.Frame(inner, bg=BORDER, height=1).pack(fill="x", pady=10)

        v = {k: tk.StringVar() for k in ("name", "address", "contact")}
        field_label(inner, "Full Name").pack(fill="x")
        ttk.Entry(inner, textvariable=v["name"], font=(FONT, 10)).pack(fill="x", pady=(2, 6))
        field_label(inner, "Address").pack(fill="x")
        ttk.Entry(inner, textvariable=v["address"], font=(FONT, 10)).pack(fill="x", pady=(2, 6))
        field_label(inner, "Contact Number").pack(fill="x")
        contact_entry(ttk.Entry(inner, textvariable=v["contact"], font=(FONT, 10)),
                      v["contact"]).pack(fill="x", pady=(2, 6))
        owner_entries = [w for w in inner.winfo_children() if isinstance(w, ttk.Entry)]
        label(inner, "11-digit mobile number. Dashes are added automatically.", 8,
              fg=MUTED).pack(anchor="w")

        btns = tk.Frame(inner, bg=CARD)
        btns.pack(fill="x", pady=(10, 0))
        save_btn = FlatButton(btns, "Add", lambda: save(), bg=TEAL,
                              hover=TEAL_DARK, pady=8)
        save_btn.pack(side="left", fill="x", expand=True)
        FlatButton(btns, "Delete", lambda: delete(), bg=CARD, fg=RED,
                   hover=RED_LIGHT, outline=RED, pady=7).pack(
            side="left", fill="x", expand=True, padx=5)
        FlatButton(btns, "Clear", lambda: clear_form(), bg=CARD, fg=TEAL,
                   hover=TEAL_LIGHT, outline=TEAL, pady=7).pack(
            side="left", fill="x", expand=True)
        FlatButton(btns, "Register a Pet", lambda: register(), bg=ORANGE,
                   hover=ORANGE_DARK, pady=8).pack(
            side="left", fill="x", expand=True, padx=(5, 0))

        label(inner, "Registered Pets", 12, True).pack(anchor="w", pady=(8, 4))
        pets_box = tk.Frame(inner, bg=CARD)
        pets_box.pack(fill="both", expand=True)

        state = {"selected": None}

        def show_pets(oid):
            for w in pets_box.winfo_children():
                w.destroy()
            pets = self.db.get_pets_of_owner(oid) if oid else []
            if not pets:
                label(pets_box, "No pets yet." if oid else
                      "Save the owner first, then add pets.", 9,
                      fg=MUTED).pack(anchor="w")
                return
            for p in pets[:4]:
                r = tk.Frame(pets_box, bg=CARD)
                r.pack(fill="x", pady=2)
                paw_icon(r, 30).pack(side="left")
                t = tk.Frame(r, bg=CARD)
                t.pack(side="left", padx=10)
                label(t, p.get_name(), 10, True).pack(anchor="w")
                label(t, f"{p.get_pet_id()} • {p.get_species()} • {p.get_breed()}", 8,
                      fg=MUTED).pack(anchor="w")
                badge(r, self.db.pet_status(p.get_pet_id())).pack(side="right")
            if len(pets) > 4:
                label(pets_box, f"+ {len(pets) - 4} more", 9, fg=MUTED).pack(anchor="w")

        def set_avatar(text):
            for w in avatar_holder.winfo_children():
                w.destroy()
            letter_icon(avatar_holder, text or "+", 64).pack()

        def refresh():
            owners = self.db.search_owner(search_var.get())
            tree.delete(*tree.get_children())
            for o in owners:
                n = len(self.db.get_pets_of_owner(o.get_owner_id()))
                tree.insert("", "end", iid=str(o.get_owner_id()), values=(
                    o.get_owner_id(), o.get_name(), o.get_address(), o.get_contact_number(),
                    f"{n} pet" + ("" if n == 1 else "s")))
            count_lbl.config(text=f"Showing {len(owners)} of {self.db.count_owners()} owners")
            if state["selected"] and tree.exists(str(state["selected"])):
                tree.selection_set(str(state["selected"]))

        def clear_form():
            state["selected"] = None
            tree.selection_remove(tree.selection())
            for var in v.values():
                var.set("")
            name_lbl.config(text="New Owner")
            id_lbl.config(text="Fill in the details and click Add.")
            set_avatar("+")
            save_btn.config(text="Add")
            show_pets(None)

        def on_select(event=None):
            sel = tree.selection()
            if not sel:
                return
            o = self.db.get_owner(int(sel[0]))
            if o is None:
                return
            state["selected"] = o.get_owner_id()
            v["name"].set(o.get_name())
            v["address"].set(o.get_address())
            v["contact"].set(o.get_contact_number())
            name_lbl.config(text=o.get_name())
            id_lbl.config(text=f"Owner ID: {o.get_owner_id()}")
            set_avatar(o.get_name())
            save_btn.config(text="Save")
            show_pets(o.get_owner_id())

        def save():
            try:
                if state["selected"]:
                    o = self.db.update_owner(state["selected"], v["name"].get(),
                                             v["address"].get(), v["contact"].get())
                    messagebox.showinfo("Saved", f"{o.get_name()} was updated.")
                else:
                    o = self.db.add_owner(v["name"].get(), v["address"].get(),
                                          v["contact"].get())
                    messagebox.showinfo("Added", f"{o.get_name()} was added (Owner ID {o.get_owner_id()}).")
                    state["selected"] = o.get_owner_id()
                refresh()
                on_select()
            except ValueError as e:
                messagebox.showerror("Invalid input", str(e))

        def delete():
            if not state["selected"]:
                messagebox.showwarning("Delete", "Select an owner from the list first.")
                return
            o = self.db.get_owner(state["selected"])
            if not messagebox.askyesno("Delete owner", f"Delete {o.get_name()}?"):
                return
            try:
                self.db.delete_owner(o.get_owner_id())
            except ValueError as e:
                messagebox.showerror("Cannot delete", str(e))
                return
            clear_form()
            refresh()

        def register():
            oid = state["selected"]
            if not oid:
                messagebox.showwarning("Register a Pet", "Select or save an owner first.")
                return
            if not self.db.get_pets_of_owner(oid):
                messagebox.showinfo("Register a Pet",
                                    "This owner has no pets yet. Add the pet first.")
                self.pet_page(owner_id=oid)
                return
            self.registration_page(owner_id=oid)

        tree.bind("<<TreeviewSelect>>", on_select)
        for e in owner_entries:
            e.bind("<Return>", lambda ev: save())
        search_var.trace_add("write", lambda *_: refresh())
        clear_form()
        refresh()
        if owner_id and tree.exists(str(owner_id)):
            tree.selection_set(str(owner_id))
            tree.see(str(owner_id))

    def registration_page(self, owner_id=None, pet_id=None):
        self.unbind("<Return>")
        body = self._shell("Registrations")
        self._page_header(body, "Register a Pet")

        top = tk.Frame(body, bg=BG)
        top.pack(fill="x")
        top.columnconfigure(0, weight=1, uniform="t")
        top.columnconfigure(1, weight=1, uniform="t")

        left = card(top)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        form = tk.Frame(left, bg=CARD)
        form.pack(fill="both", expand=True, padx=22, pady=14)
        label(form, "Registration Details", 13, True).pack(anchor="w", pady=(0, 6))

        v = {k: tk.StringVar() for k in ("owner", "pet", "date", "valid", "pet_id")}
        field_label(form, "Owner").pack(fill="x")
        owner_cb = ttk.Combobox(form, textvariable=v["owner"], font=(FONT, 10))
        owner_cb.pack(fill="x", pady=(2, 6))
        field_label(form, "Pet").pack(fill="x")
        pet_cb = ttk.Combobox(form, textvariable=v["pet"], font=(FONT, 10))
        pet_cb.pack(fill="x", pady=(2, 6))

        row = tk.Frame(form, bg=CARD)
        row.pack(fill="x")
        row.columnconfigure(0, weight=1, uniform="r")
        row.columnconfigure(1, weight=1, uniform="r")
        field_label(row, "Date Registered (YYYY-MM-DD)").grid(row=0, column=0, sticky="w")
        field_label(row, "Valid For").grid(row=0, column=1, sticky="w", padx=(8, 0))
        ttk.Entry(row, textvariable=v["date"], font=(FONT, 10)).grid(
            row=1, column=0, sticky="ew", pady=(2, 6))
        ttk.Combobox(row, textvariable=v["valid"], state="readonly",
                     values=list(Registration.VALIDITY_OPTIONS),
                     font=(FONT, 10)).grid(row=1, column=1, sticky="ew",
                                           padx=(8, 0), pady=(2, 6))
        field_label(form, "Pet ID (auto-filled)").pack(fill="x")
        ttk.Entry(form, textvariable=v["pet_id"], state="readonly",
                  font=(FONT, 10)).pack(fill="x", pady=(2, 6))
        label(form, "Type a name or pick from the list. New owners and pets "
                    "will be added automatically.", 8, fg=MUTED).pack(anchor="w")
        label(form, "Registration is free of charge.", 9, True, fg=TEAL).pack(
            anchor="w", pady=(2, 8))

        btns = tk.Frame(form, bg=CARD)
        btns.pack(fill="x")
        FlatButton(btns, "Register Pet", lambda: register(), bg=ORANGE,
                   hover=ORANGE_DARK, font=(FONT, 11, "bold"), pady=8).pack(
            side="left", fill="x", expand=True)
        FlatButton(btns, "Clear", lambda: reset_form(), bg=CARD, fg=TEAL,
                   hover=TEAL_LIGHT, outline=TEAL, font=(FONT, 11, "bold"),
                   pady=7).pack(side="left", fill="x", expand=True, padx=(10, 0))

        right = card(top)
        right.grid(row=0, column=1, sticky="nsew")
        cert = tk.Frame(right, bg=CARD, highlightthickness=1,
                        highlightbackground="#D9D2C5")
        cert.pack(fill="both", expand=True, padx=20, pady=16)

        rec = card(body)
        rec.pack(fill="both", expand=True, pady=(16, 0))
        rtop = tk.Frame(rec, bg=CARD)
        rtop.pack(fill="x", padx=18, pady=(12, 8))
        label(rtop, "Registration Records", 13, True).pack(side="left")
        FlatButton(rtop, "Delete Record", lambda: delete_reg(), bg=CARD, fg=RED,
                   hover=RED_LIGHT, outline=RED, font=(FONT, 9, "bold"),
                   pady=5).pack(side="right")
        search_var = tk.StringVar()
        self._search_box(rtop, search_var, "Search reg. no., pet or owner...").pack(
            side="right", padx=12, ipadx=60)
        cols = [("reg", "Reg. No.", 110, "w"), ("pet", "Pet", 150, "w"),
                ("owner", "Owner", 150, "w"), ("date", "Registered", 100, "w"),
                ("until", "Valid Until", 100, "w"), ("status", "Status", 80, "w")]
        tframe, tree = self._make_tree(rec, cols, height=3)
        tframe.pack(fill="both", expand=True, padx=18, pady=(0, 12))

        owner_map = {}
        pet_map = {}

        def render_certificate(reg, pet, owner, preview=False):
            for w in cert.winfo_children():
                w.destroy()
            if pet is None:
                box = tk.Frame(cert, bg=CARD)
                box.place(relx=0.5, rely=0.5, anchor="center")
                paw_icon(box, 70, fg="#CFC8BC", circle="#F3EFE8").pack()
                label(box, reg or "Enter an owner and a pet\nto preview the certificate.",
                      10, fg=MUTED, justify="center").pack(pady=8)
                return
            label(cert, "CERTIFICATE OF PET REGISTRATION", 12, True,
                  fg=TEAL).pack(pady=(14, 0))
            label(cert, f"Reg. No. {reg.get_registration_id()}" +
                  ("  (preview)" if preview else ""), 9, fg=MUTED).pack()
            paw_icon(cert, 70, fg=ORANGE, circle=ORANGE_LIGHT).pack(pady=8)
            label(cert, pet.get_name(), 18, True).pack()
            label(cert, f"{pet.get_pet_id()} • {pet.get_species()} • {pet.get_breed()} "
                        f"• {pet.get_sex()}", 9, fg=MUTED).pack()
            tk.Frame(cert, bg=BORDER, height=1).pack(fill="x", padx=24, pady=8)
            grid = tk.Frame(cert, bg=CARD)
            grid.pack(fill="x", padx=24)
            for i, (head, val) in enumerate([
                    ("Owner", owner.get_name() if owner else "-"),
                    ("Registered", fmt_date(reg.get_date_registered())),
                    ("Valid Until", fmt_date(reg.get_valid_until()))]):
                grid.columnconfigure(i, weight=1, uniform="c")
                field_label(grid, head).grid(row=0, column=i)
                label(grid, val, 10, True).grid(row=1, column=i)
            badge(cert, reg.get_status(), reg.get_status().upper()).pack(pady=10)

        def load_owners():
            labels, mapping = self._owner_choices()
            owner_map.clear()
            owner_map.update(mapping)
            owner_cb["values"] = labels

        def resolve(text, mapping, items, key):
            text = text.strip()
            if text in mapping:
                return mapping[text], 1
            hits = [i for i in items if i.get_name().lower() == text.lower()]
            if len(hits) == 1:
                return key(hits[0]), 1
            return None, len(hits)

        def resolve_owner():
            return resolve(v["owner"].get(), owner_map, self.db.get_owners(),
                           lambda o: o.get_owner_id())

        def resolve_pet(oid):
            pets = self.db.get_pets_of_owner(oid) if oid else []
            return resolve(v["pet"].get(), pet_map, pets, lambda p: p.get_pet_id())

        def filter_list(combo, labels, text):
            t = text.strip().lower()
            combo["values"] = [l for l in labels if t in l.lower()] if t else labels

        def on_owner(event=None):
            oid, _ = resolve_owner()
            pets = self.db.get_pets_of_owner(oid) if oid else []
            pet_map.clear()
            pet_map.update({f"{p.get_name()} ({p.get_pet_id()})": p.get_pet_id() for p in pets})
            pet_cb["values"] = list(pet_map)
            if "(PET-" in v["pet"].get() and v["pet"].get() not in pet_map:
                v["pet"].set("")
            update_preview()

        def update_preview(*_):
            oid, _ = resolve_owner()
            pid, _ = resolve_pet(oid)
            v["pet_id"].set(pid or ("(new)" if v["pet"].get().strip() else ""))
            pet = self.db.get_pet(pid) if pid else None
            if pet is None:
                o, p = v["owner"].get().strip(), v["pet"].get().strip()
                msg = None
                if o and p:
                    msg = (f"New record: {p}\n"
                           "Click Register Pet to enter the\nremaining details.")
                render_certificate(msg, None, None)
                return
            try:
                d = datetime.strptime(v["date"].get().strip(), "%Y-%m-%d").date()
            except ValueError:
                d = date.today()
            years = Registration.VALIDITY_OPTIONS.get(v["valid"].get(), 1)
            temp = Registration(self.db.next_registration_id(d.year), pid,
                                pet.get_owner_id(), d, years)
            render_certificate(temp, pet, self.db.get_owner(pet.get_owner_id()),
                               preview=True)

        def reset_form(preset_owner=None, preset_pet=None):
            load_owners()
            v["owner"].set(self._owner_label(self.db.get_owner(preset_owner))
                           if preset_owner else "")
            v["pet"].set("")
            v["date"].set(fmt_date(date.today()))
            v["valid"].set("1 year")
            on_owner()
            if preset_pet:
                for lbl, pid in pet_map.items():
                    if pid == preset_pet:
                        v["pet"].set(lbl)
            update_preview()

        def refresh_records():
            k = search_var.get().strip().lower()
            tree.delete(*tree.get_children())
            for r in self.db.get_registrations():
                pet = self.db.get_pet(r.get_pet_id())
                owner = self.db.get_owner(r.get_owner_id())
                pet_txt = f"{pet.get_name()} ({pet.get_pet_id()})" if pet else r.get_pet_id()
                own_txt = owner.get_name() if owner else "-"
                if k and not any(k in s.lower() for s in
                                 (r.get_registration_id(), pet_txt, own_txt)):
                    continue
                tree.insert("", "end", iid=r.get_registration_id(), tags=(r.get_status(),),
                            values=(r.get_registration_id(), pet_txt, own_txt,
                                    fmt_date(r.get_date_registered()),
                                    fmt_date(r.get_valid_until()), r.get_status()))

        def on_record(event=None):
            sel = tree.selection()
            if not sel:
                return
            reg = next((r for r in self.db.get_registrations()
                        if r.get_registration_id() == sel[0]), None)
            if reg:
                render_certificate(reg, self.db.get_pet(reg.get_pet_id()),
                                   self.db.get_owner(reg.get_owner_id()))

        def register():
            owner_txt, pet_txt = v["owner"].get().strip(), v["pet"].get().strip()
            if not owner_txt or not pet_txt:
                messagebox.showerror("Missing data",
                                     "Please enter the owner's name and the pet's name.")
                return
            try:
                d = datetime.strptime(v["date"].get().strip(), "%Y-%m-%d").date()
            except ValueError:
                messagebox.showerror("Invalid date",
                                     "Date must be in YYYY-MM-DD format, e.g. 2026-10-04.")
                return
            if d > date.today():
                messagebox.showerror("Invalid date",
                                     "Registration date cannot be in the future.")
                return
            years = Registration.VALIDITY_OPTIONS[v["valid"].get()]

            oid, n = resolve_owner()
            if oid is None:
                if n > 1:
                    messagebox.showerror("Pick an owner",
                                         f"There are {n} owners named {owner_txt}. "
                                         "Please pick the right one from the list.")
                    return
                data = self._quick_form(
                    "New Owner", f"{owner_txt} is not in the records yet.\n"
                                 "Enter the owner's details:",
                    [("address", "Address", None, ""),
                     ("contact", "Contact Number", None, "")])
                if data is None:
                    return
                try:
                    owner = self.db.add_owner(owner_txt, data["address"], data["contact"])
                except ValueError as e:
                    messagebox.showerror("Invalid input", str(e))
                    return
                oid = owner.get_owner_id()

            pid, n = resolve_pet(oid)
            if pid is None:
                if n > 1:
                    messagebox.showerror("Pick a pet",
                                         f"This owner has {n} pets named {pet_txt}. "
                                         "Please pick the right one from the list.")
                    return
                data = self._quick_form(
                    "New Pet", f"{pet_txt} is not in the records yet.\n"
                               "Enter the pet's details:",
                    [("species", "Type", ["Dog", "Cat"], "Dog"),
                     ("breed", "Breed", list(Dog.BREEDS), ""),
                     ("sex", "Sex", list(Pet.SEXES), "Male"),
                     ("color", "Color", None, "")])
                if data is None:
                    load_owners()
                    on_owner()
                    return
                try:
                    pid = self.db.register_pet(data["species"], pet_txt, data["breed"],
                                               data["sex"], data["color"], oid).get_pet_id()
                except ValueError as e:
                    messagebox.showerror("Invalid input", str(e))
                    return

            try:
                reg = self.db.add_registration(pid, oid, d, years)
            except ValueError as e:
                messagebox.showerror("Cannot register", str(e))
                return
            pet = self.db.get_pet(pid)
            messagebox.showinfo("Registered",
                                f"{pet.get_name()} is now registered.\n"
                                f"Reg. No. {reg.get_registration_id()}\n"
                                f"Valid until {fmt_date(reg.get_valid_until())}")
            reset_form()
            refresh_records()
            tree.selection_set(reg.get_registration_id())
            tree.see(reg.get_registration_id())

        def delete_reg():
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Delete", "Select a registration record first.")
                return
            if messagebox.askyesno("Delete record", f"Delete registration {sel[0]}?"):
                self.db.delete_registration(sel[0])
                refresh_records()
                update_preview()

        owner_cb.bind("<<ComboboxSelected>>", on_owner)
        pet_cb.bind("<<ComboboxSelected>>", update_preview)

        def owner_typed(event=None):
            filter_list(owner_cb, list(owner_map), v["owner"].get())
            on_owner()

        def pet_typed(event=None):
            filter_list(pet_cb, list(pet_map), v["pet"].get())
            update_preview()
        owner_cb.bind("<KeyRelease>", owner_typed)
        pet_cb.bind("<KeyRelease>", pet_typed)
        v["valid"].trace_add("write", update_preview)
        v["date"].trace_add("write", update_preview)
        tree.bind("<<TreeviewSelect>>", on_record)
        search_var.trace_add("write", lambda *_: refresh_records())

        reset_form(owner_id, pet_id)
        refresh_records()


if __name__ == "__main__":
    app = PetRegistrySystem()
    app.mainloop()
