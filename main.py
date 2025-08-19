from flask import Flask, render_template, request
from function import palette_colours_show
import os

app = Flask(__name__)

@app.route('/', methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Ensure upload folder exists
        os.makedirs("static/uploads", exist_ok=True)
        file = request.files["image"]
        # Check for valid image formats
        if file.filename.lower().endswith((".png", ".jpg", ".jpeg")):
            file_path = os.path.join("static", "uploads", file.filename)
            file.save(file_path)
            # Generate palette and save image
            colours = palette_colours_show(file_path)
            # Render template with image, palette, and hex codes
            return render_template("home.html", image_path=file_path, plot_path="static/colours.png",
                                   colour_list=colours)
        else:
            return "Format invalid!"
    # GET request: show form
    return render_template("home.html")

if __name__ == '__main__':
    app.run(debug=True)
