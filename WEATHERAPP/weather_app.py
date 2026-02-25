from flask import Flask, render_template, request
from weather_service import get_weather 
import webbrowser # To open the web browser automatically
from dotenv import load_dotenv
load_dotenv() # Load environment variables from .env file

app = Flask(__name__)

@app.route("/") # Define the home route to render the index.html template
def home():
    return render_template("index.html")

@app.route("/weather", methods = ["POST"]) # Define the weather route to handle form submission and display results
def weather():
    city = request.form.get("city")
    try:
        data = get_weather(city)
        return render_template("result.html", weather=data)
        
    except:
        return "City not found or API error"

if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True , use_reloader=False)

        

