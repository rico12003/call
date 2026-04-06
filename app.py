from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home ():
    return render_template("home.html")

@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        message = request.form['message']
        return render_template('result.html', name=name ,message=message)
    return render_template('form.html')
if __name__ == '__main__':
    app.run(debug=True)