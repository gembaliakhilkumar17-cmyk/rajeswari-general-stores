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
    "gstin": "37BVHPG3033L1ZJ"
}

BRANDS = [
    {"name": "Apex", "category": "Floor Cleaner", "description": "Floor cleaning products"},
    {"name": "Devdarshan", "category": "Dhoop", "description": "Devotional dhoop products"},
    {"name": "Sparsh", "category": "Masala", "description": "Spices and masala products"},
    {"name": "Vivi", "category": "Honey", "description": "Honey products"},
    {"name": "Noble Hygiene", "category": "Baby & Adult Care", "description": "Baby diapers, baby wipes and adult diapers"},
    {"name": "Bengal Tiger", "category": "Tea Powder", "description": "Tea powder products"},
    {"name": "Ashika", "category": "Agarbatti", "description": "Incense sticks"},
    {"name": "Jabardast", "category": "Tea", "description": "Tea products"}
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
            "message": message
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
