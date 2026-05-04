# Flask => flask ek web framework hai jo Python me likha gaya hai. Flask lightweight aur flexible hai, aur web applications banane ke liye use hota hai. Flask me aap easily routes define kar sakte hain, templates use kar sakte hain, aur databases ke sath interact kar sakte hain.
# Flask ko install karne ke liye aap pip command ka use kar sakte hain:
# pip install Flask
# Flask application banane ke liye aapko pehle Flask module ko import karna hoga, aur phir ek Flask app create karna hoga. Yahan ek simple example diya gaya hai:

# __name__ => __name__ ek special variable hai jo Python me har module ke liye automatically define hota hai. Jab aap ek Python file ko directly run karte hain, to __name__ ki value '__main__' hoti hai. Agar aap us file ko kisi aur module se import karte hain, to __name__ ki value us module ke naam ke barabar hoti hai. Flask me __name__ ka use karke app create karna isliye important hai, kyunki Flask ko pata chal jata hai ki app kis context me run ho raha hai.
from flask import Flask

# flask templates => Flask me templates ka use karke aap dynamic HTML pages create kar sakte hain. Flask me Jinja2 template engine use hota hai, jo aapko Python code ko HTML ke andar embed karne ki suvidha deta hai. Aap templates folder me apne HTML files rakh sakte hain, aur phir unhe render_template function ke through render kar sakte hain.
# flask routes => Flask me routes define karne ke liye aap @app.route decorator ka use karte hain. Routes aapke web application ke URLs ko define karte hain, aur unke corresponding functions ko specify karte hain jo un URLs par request aane par execute hote hain. Yahan ek example diya gaya hai:
# from flask import Flask, render_template

# request => Flask me request object ka use karke aap incoming HTTP requests ke data ko access kar sakte hain. Request object me aap form data, query parameters, headers, aur cookies jaise information ko access kar sakte hain. Yahan ek example diya gaya hai:
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    return 'Hello, World!'

@app.route('/user/<name>')
def user(name):
    return f'Hello, {name}!'
@app.route('/submit', methods=['POST'])
def submit():
    data = request.form['data']
    return f'You submitted: {data}'
if __name__ == '__main__':
    app.run(debug=True)




# example2:
from flask import Flask
app = Flask(__name__)
@app.route('/')
def hello_world():
    return 'Hello, World!'
if __name__ == '__main__':
    app.run(debug=True)




# example3:
from flask import Flask, render_template
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('home.html')
if __name__ == '__main__':
    app.run(debug=True)
