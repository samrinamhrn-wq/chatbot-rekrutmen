from flask import Flask, request, jsonify, render_template
from fsm import Rekrutmen,State

app = Flask(__name__)
bot = Rekrutmen()

@app.route('/')
@app.route('/index.html')
def index():
    return render_template('index.html')

@app.route('/lowongan.html')
def lowongan():
    return render_template('lowongan.html')

@app.route('/tentang.html')
def tentang():
    return render_template('tentang.html')

@app.route('/kontak.html')
def kontak():
    return render_template('kontak.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    bot.proses(data['message'])
    #card tambahan disini
    if(bot.state==State.Input_profesi_dipilih):
            return jsonify({
    "type":"cards",
    "response":bot.respon,
    "cards":[
        {"title":"Frontend developer",
         "value":"Frontend developer"
         },
         {"title":"backend developer",
         "value":"backend developer"
         }
    ]
})







#######


    return jsonify({
         "type":"text",
         "response": bot.respon})

if __name__ == '__main__':
    app.run(debug=True)