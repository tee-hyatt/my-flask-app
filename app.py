# Import Flask to create a web application and render HTML templates.
from flask import Flask, render_template

# Create the Flask application object to manage requests and routes.
app = Flask(__name__)

# When the browser requests the homepage, Flask runs this function.
# render_template loads HTML from a separate file.
@app.route("/")
def home():
    return render_template("home.html")

# Connect the /about URL to the About page.
@app.route("/about")
def about():
    return render_template("about.html")

# Connect the /contact URL to the Contact page.
@app.route("/contact")
def contact():
    return render_template("contact.html")

# Start the local Flask development server.
if __name__ == "__main__":
    app.run(debug=True)