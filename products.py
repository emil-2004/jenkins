"""Product catalog data for Atelier Vera clothing brand."""

CATEGORIES = [
    ("all", "All"),
    ("outerwear", "Outerwear"),
    ("knitwear", "Knitwear"),
    ("essentials", "Essentials"),
    ("accessories", "Accessories"),
]

PRODUCTS = [
    {
        "slug": "structured-wool-coat",
        "name": "Structured Wool Coat",
        "category": "outerwear",
        "price": 320,
        "color": "Camel",
        "swatch": "#B89778",
        "sizes": ["XS", "S", "M", "L"],
        "featured": True,
        "description": (
            "Tailored single-breasted coat crafted from double-faced virgin wool. "
            "Designed with a relaxed shoulder, horn buttons, and deep welt pockets."
        ),
        "details": [
            "100% Virgin Wool",
            "Relaxed tailored fit",
            "Dry clean only",
            "Made in Portugal",
        ],
    },
    {
        "slug": "merino-ribbed-sweater",
        "name": "Merino Ribbed Sweater",
        "category": "knitwear",
        "price": 165,
        "color": "Oatmeal",
        "swatch": "#D9D0C1",
        "sizes": ["XS", "S", "M", "L", "XL"],
        "featured": True,
        "description": (
            "Midweight fisherman-rib crewneck spun from extra-fine Australian merino wool. "
            "Naturally breathable with a soft, structured drape."
        ),
        "details": [
            "100% Extra-Fine Merino Wool",
            "Regular fit",
            "Hand wash cold, dry flat",
            "Made in Italy",
        ],
    },
    {
        "slug": "organic-poplin-shirt",
        "name": "Organic Poplin Shirt",
        "category": "essentials",
        "price": 115,
        "color": "Crisp Ivory",
        "swatch": "#F2EFE9",
        "sizes": ["XS", "S", "M", "L"],
        "featured": True,
        "description": (
            "Everyday button-down cut from crisp organic cotton poplin with mother-of-pearl "
            "buttons and a gently curved hem."
        ),
        "details": [
            "100% GOTS Organic Cotton",
            "Slightly oversized fit",
            "Machine wash cold",
            "Made in Portugal",
        ],
    },
    {
        "slug": "pleated-linen-trousers",
        "name": "Pleated Linen Trousers",
        "category": "essentials",
        "price": 150,
        "color": "Charcoal",
        "swatch": "#383633",
        "sizes": ["XS", "S", "M", "L"],
        "featured": False,
        "description": (
            "High-waisted wide-leg trousers with double front pleats in heavyweight Belgian linen."
        ),
        "details": [
            "100% European Flax Linen",
            "High-rise wide leg",
            "Machine wash gentle",
            "Made in Portugal",
        ],
    },
    {
        "slug": "cropped-field-jacket",
        "name": "Cropped Field Jacket",
        "category": "outerwear",
        "price": 245,
        "color": "Olive",
        "swatch": "#5A624B",
        "sizes": ["S", "M", "L", "XL"],
        "featured": False,
        "description": (
            "Utility-inspired cropped jacket in water-repellent waxed cotton canvas "
            "with a tonal corduroy collar."
        ),
        "details": [
            "100% Waxed Cotton Canvas",
            "Boxy cropped fit",
            "Spot clean only",
            "Made in England",
        ],
    },
    {
        "slug": "cashmere-wrap-scarf",
        "name": "Cashmere Wrap Scarf",
        "category": "accessories",
        "price": 135,
        "color": "Espresso",
        "swatch": "#4B3A30",
        "sizes": ["One Size"],
        "featured": False,
        "description": (
            "Generously sized fringed scarf woven from brushed Grade-A Mongolian cashmere."
        ),
        "details": [
            "100% Recycled & Virgin Cashmere",
            "200cm x 70cm",
            "Dry clean or hand wash cold",
            "Made in Scotland",
        ],
    },
]


def get_products(category=None):
    """Return all products or filter by category slug."""
    if not category or category == "all":
        return PRODUCTS
    return [p for p in PRODUCTS if p["category"] == category]


def get_product_by_slug(slug):
    """Return a single product dict by slug, or None."""
    return next((p for p in PRODUCTS if p["slug"] == slug), None)
