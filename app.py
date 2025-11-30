from flask import Flask

# Create the Flask application object
app = Flask(__name__)

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    fahrenheit = celsius * 9.0 / 5 + 32
    return fahrenheit

@app.route('/convert/<celsius>')
def convert(celsius):
    """Convert the given Celsius value (from URL) to Fahrenheit."""
    try:
        # URL gives us a string; convert to float
        celsius_value = float(celsius)
    except ValueError:
        return f'"{celsius}" is not a valid number.'

    fahrenheit_value = celsius_to_fahrenheit(celsius_value)
    return f"{celsius_value} degrees C is {fahrenheit_value:.1f} degrees F"

@app.route('/')
def hello_world():
    """View function for the root URL ("/")."""
    return '<h1>Hello World :)</h1>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"


if __name__ == '__main__':
    # Start the development web server
    app.run()