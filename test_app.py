from flask import Flask, request

app = Flask(__name__)

@app.route('/test', methods=['GET', 'POST'])
def test():
    if request.method == 'POST':
        print('POST request received')
        print('Form data:', request.form)
        return 'POST request received successfully!'
    return 'GET request received successfully!'

if __name__ == '__main__':
    app.run(port=8081, debug=True)