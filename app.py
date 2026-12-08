"""Flask application for Atelier Vera clothing brand."""

import os
from flask import Flask, abort, flash, jsonify, redirect, render_template, request, session, url_for

from products import CATEGORIES, PRODUCTS, get_product_by_slug, get_products


def create_app():
    """Application factory for the clothing brand web app."""
    app = Flask(__name__)
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "atelier-vera-dev-secret-key")

    @app.context_processor
    def inject_bag_count():
        bag = session.get("bag", [])
        total_items = sum(item["quantity"] for item in bag)
        return {"bag_count": total_items}

    @app.route("/")
    def index():
        featured = [p for p in PRODUCTS if p.get("featured")]
        return render_template("index.html", featured_products=featured)

    @app.route("/shop")
    def shop():
        active_category = request.args.get("category", "all").lower()
        valid_categories = {slug for slug, _ in CATEGORIES}
        if active_category not in valid_categories:
            active_category = "all"
        filtered_products = get_products(active_category)
        return render_template(
            "shop.html",
            products=filtered_products,
            categories=CATEGORIES,
            active_category=active_category,
        )

    @app.route("/product/<slug>")
    def product_detail(slug):
        product = get_product_by_slug(slug)
        if product is None:
            abort(404)
        return render_template("product.html", product=product)

    @app.route("/bag")
    def bag():
        bag_items = session.get("bag", [])
        enriched_items = []
        subtotal = 0

        for item in bag_items:
            product = get_product_by_slug(item["slug"])
            if product is None:
                continue
            line_total = product["price"] * item["quantity"]
            subtotal += line_total
            enriched_items.append(
                {
                    "product": product,
                    "size": item["size"],
                    "quantity": item["quantity"],
                    "line_total": line_total,
                }
            )

        return render_template("bag.html", items=enriched_items, subtotal=subtotal)

    @app.route("/bag/add", methods=["POST"])
    def add_to_bag():
        slug = request.form.get("slug", "")
        size = request.form.get("size", "")
        product = get_product_by_slug(slug)

        if product is None:
            abort(404)

        if size not in product["sizes"]:
            size = product["sizes"][0]

        bag_items = session.get("bag", [])
        updated = False
        for item in bag_items:
            if item["slug"] == slug and item["size"] == size:
                item["quantity"] += 1
                updated = True
                break

        if not updated:
            bag_items.append({"slug": slug, "size": size, "quantity": 1})

        session["bag"] = bag_items
        session.modified = True
        flash(f"Added {product['name']} ({size}) to your bag.")
        return redirect(url_for("product_detail", slug=slug))

    @app.route("/bag/remove", methods=["POST"])
    def remove_from_bag():
        slug = request.form.get("slug", "")
        size = request.form.get("size", "")
        bag_items = session.get("bag", [])
        session["bag"] = [
            item
            for item in bag_items
            if not (item["slug"] == slug and item["size"] == size)
        ]
        session.modified = True
        flash("Item removed from your bag.")
        return redirect(url_for("bag"))

    @app.route("/about")
    def about():
        return render_template("about.html")

    @app.route("/health")
    def health():
        return jsonify({"status": "ok", "brand": "Atelier Vera"}), 200

    @app.errorhandler(404)
    def page_not_found(_error):
        return render_template("404.html"), 404

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
