from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)

database = {

    "NPTEL26CS81S450500721": {

        "name": "RITESH PRASHANT UPADHYE",

        "course": "Reinforcement Learning",

        "score": "55%",

        "assignment": "23.5/25",

        "exam": "31.5/75",

        "duration": "Jan-Apr 2026",

        "pdf": "NOC26CS81S450500721.pdf"
    }
}

@app.route('/')
def home():

    return '''
    <h2>Certificate Verification System</h2>

    <a href="/verify?id=NPTEL26CS81S450500721">
    Open Verification
    </a>
    '''

@app.route('/verify')
def verify():

    cert_id = request.args.get('id')

    if cert_id in database:

        data = database[cert_id]

        return render_template(
            'verify.html',
            cert_id=cert_id,
            data=data
        )

    return "<h1>Invalid Certificate</h1>"

@app.route('/certificates/<filename>')
def certificates(filename):

    return send_from_directory(
        'certificates',
        filename
    )

if __name__ == '__main__':

    app.run(
        debug=True,
        host='0.0.0.0',
        port=5050
    )