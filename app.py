from urllib.parse import quote
from flask import Flask, render_template, jsonify, request, redirect, Response

app = Flask(__name__)

SHOP = {
    "name": "RAJESWARI GENERAL STORES",
    "proprietor": "GEMBALI RAMESH KUMAR",
    "phone": "7780298257",
    "whatsapp": "917780298257",
    "email": "gembalirameshkumar123@gmail.com",
    "address": "Door No. 34/156, Gowdu Street, Bobbili - 535558, Vizianagaram District, Andhra Pradesh",
    "gstin": "37BVHPG3033L1ZJ",
    "banner_image": "images/shop-banner.jpg",
    "parents_image": "images/parents-shop.jpg",
    "intro_video": "videos/shop-intro.mp4",
}

BRANDS = [
    {
        "name": "Apex",
        "category": "Floor Cleaner",
        "image": "products/apex-floor-cleaner.jpg",
        "description": "Floor cleaning products and home care bottles",
        "products": [
            {"name": "Apex Floor Cleaner Range", "image": "products/apex-floor-cleaner.jpg"},
        ],
    },
    {
        "name": "Devdarshan",
        "category": "Dhoop",
        "image": "products/devdarshan-dev-sundaram.jpg",
        "description": "Devotional sambrani cups and dhoop packs",
        "products": [
            {"name": "Dev Sundaram Sambrani Cup", "image": "products/devdarshan-dev-sundaram.jpg"},
            {"name": "Sri Pooja Super Classic Sambrani", "image": "products/sri-pooja-sambrani.jpg"},
        ],
    },
    {
        "name": "Sparsh",
        "category": "Masala",
        "image": "products/sparsh-soya-chunks.jpg",
        "description": "Spices, masala powders, and soya chunks",
        "products": [
            {"name": "Sparsh Soya Chunks", "image": "products/sparsh-soya-chunks.jpg"},
            {"name": "Sparsh Masala Range", "image": "products/sparsh-masala-range.jpg"},
            {"name": "Sparsh Display Packs", "image": "products/sparsh-display-wall.jpg"},
        ],
    },
    {
        "name": "Vivi",
        "category": "Honey",
        "image": "products/vivi-honey-jars.jpg",
        "description": "Pure honey jars and retail packs",
        "products": [
            {"name": "Vivi Honey Mini Jars", "image": "products/vivi-honey-jars.jpg"},
            {"name": "Vivi Honey Pack", "image": "products/vivi-honey-pack.jpg"},
        ],
    },
    {
        "name": "Noble Hygiene",
        "category": "Baby & Adult Care",
        "image": "products/friends-adult-dry-pants.jpg",
        "description": "Baby diapers, baby wipes and adult diapers",
        "products": [
            {"name": "Friends Adult Dry Pants", "image": "products/friends-adult-dry-pants.jpg"},
            {"name": "Teddyy Baby Diaper Pants", "image": "products/teddyy-baby-diaper-pants.jpg"},
            {"name": "Teddyy 30-Pack Diaper Pants", "image": "products/teddyy-diaper-pack.jpg"},
            {"name": "Store Diaper Rack", "image": "products/noble-hygiene-rack.jpg"},
        ],
    },
    {
        "name": "Bengal Tiger",
        "category": "Tea Powder",
        "image": "products/bengal-tiger-elaichi-jars.jpg",
        "description": "Elaichi chai jars and tea powder stock",
        "products": [
            {"name": "Bengal Tiger Elaichi Chai Jars", "image": "products/bengal-tiger-elaichi-jars.jpg"},
            {"name": "Bengal Tiger Shelf Stock", "image": "products/bengal-tiger-shelf.jpg"},
        ],
    },
    {
        "name": "Ashika",
        "category": "Agarbatti",
        "image": "products/ashika-diamond-incense.jpg",
        "description": "Incense sticks, diamond agarbatti, and pure camphor",
        "products": [
            {"name": "Ashika Diamond Incense", "image": "products/ashika-diamond-incense.jpg"},
            {"name": "Ashika 100% Pure Camphor", "image": "products/ashika-camphor.jpg"},
        ],
    },
    {
        "name": "Jabardast",
        "category": "Tea",
        "image": "products/zabardast-elaichi-chai-pack.jpg",
        "description": "Elaichi chai packs and retail strips",
        "products": [
            {"name": "Jabardast Elaichi Chai Pack", "image": "products/zabardast-elaichi-chai-pack.jpg"},
            {"name": "Jabardast Elaichi Chai Strip", "image": "products/zabardast-elaichi-chai-strip.jpg"},
        ],
    },
    {
        "name": "Yasoda Krishna",
        "category": "Ghee",
        "image": "products/yasoda-krishna-cow-ghee.jpg",
        "description": "Cow ghee jars for daily and festive use",
        "products": [
            {"name": "Yasoda Krishna Cow Ghee", "image": "products/yasoda-krishna-cow-ghee.jpg"},
        ],
    },
]


@app.route("/")
def home():
    return render_template("index.html", shop=SHOP, brands=BRANDS)


@app.route("/about")
def about():
    return render_template("about.html", shop=SHOP)


@app.route("/products")
def products():
    return render_template("products.html", shop=SHOP, brands=BRANDS)


@app.route("/contact")
def contact():
    return render_template("contact.html", shop=SHOP)


@app.route("/api/shop")
def shop_api():
    return jsonify(SHOP)


@app.route("/api/brands")
def brands_api():
    return jsonify(BRANDS)


@app.route("/whatsapp", methods=["GET", "POST"])
def whatsapp():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        message = data.get("message", "Hello, I would like to enquire about your products.")
        return jsonify({
            "status": "success",
            "phone": SHOP["whatsapp"],
            "message": message,
        })

    custom_msg = request.args.get("message", "Hello Rajeswari General Stores, I would like to enquire about your products.")
    wa_url = f"https://wa.me/{SHOP['whatsapp']}?text={quote(custom_msg)}"
    return redirect(wa_url)


@app.route("/sitemap.xml")
def sitemap():
    base_url = request.url_root.rstrip("/")
    pages = ["/", "/about", "/products", "/contact"]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://sitemaps.org">']
    for page in pages:
        xml.append(f"  <url><loc>{base_url}{page}</loc><changefreq>weekly</changefreq></url>")
    xml.append("</urlset>")
    return Response("\n".join(xml), mimetype="application/xml")


@app.route("/robots.txt")
def robots():
    base_url = request.url_root.rstrip("/")
    content = f"User-agent: *\nAllow: /\nSitemap: {base_url}/sitemap.xml\n"
    return Response(content, mimetype="text/plain")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("index.html", shop=SHOP, brands=BRANDS), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
