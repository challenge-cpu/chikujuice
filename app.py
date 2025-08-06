from flask import Flask, render_template, request, abort, make_response
import base64

app = Flask(__name__)
app.config['SECRET_KEY'] = 'squid-ctf-2025'
app.config['FLAG'] = base64.b64encode(b"ctf7{SquidHacker2025}").decode('utf-8')

@app.route('/')
def home():
    response = make_response(render_template('home.html'))
    response.headers['X-Hint'] = 'The path lies in the shadows'
    return response

@app.route('/secret', methods=['GET', 'POST'])
def secret():
    if request.method == 'POST':
        user_input = request.form.get('passkey')
        if user_input == 'unlock_the_vault':
            flag = base64.b64decode(app.config['FLAG']).decode('utf-8')
            return render_template('flag.html', flag=flag)
        else:
            return render_template('secret.html', error="Access Denied. Try again.")
    return render_template('secret.html')

@app.route('/fag')
def fag():
    return render_template('fag.html')

# Misdirection route
@app.route('/gameover')
def fake_gameover():
    return render_template('fake.html', fake_flag="CyberX{Eliminated}")

if __name__ == '__main__':

    app.run(debug=True, host='0.0.0.0', port=5000)
