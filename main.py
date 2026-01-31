from flask import Flask, render_template, request
from flask_mail import Mail, Message
import os

app = Flask(__name__)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'simojucael@gmail.com'
app.config['MAIL_PASSWORD'] = os.environ.get('PASSWORD')
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
mail = Mail(app)

@app.route('/home', methods=['GET', 'POST'])
@app.route('/', methods=['GET', 'POST'])
def home() :

    if request.method == 'POST' :
        msg = Message('Hey', sender='noreply@demo.com', recipients=['simojucael@gmail.com'])
        msg.body = "Hey how are you? Is everything OKAY?"
        mail.send(msg)
        return "Send_email."
    return render_template('index.html')


if __name__ == '__main__' :
    app.run(debug=True)