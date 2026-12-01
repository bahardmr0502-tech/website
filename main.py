from flask import Flask, url_for
import random
import os
app = Flask(__name__)
bilgiler = ['2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50 den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.', 
              'Akıllı telefon bağımlılığı, sosyal ilişkilerde azalmaya, uyku bozukluklarına ve dikkat dağınıklığına yol açabilir.',
              'Akıllı telefon bağımlılığı, özellikle gençler arasında artan bir sorun olarak görülmektedir.',
              'Akıllı telefon bağımlılığı, iş ve okul performansını olumsuz etkileyebilir ve günlük yaşam aktivitelerini sınırlayabilir.',
              'Akıllı telefon bağımlılığı, psikolojik sağlık sorunlarına, depresyon ve anksiyete gibi durumlara yol açabilir.']
@app.route("/")
def home():
    return "<h1>Ana Sayfa</h1><a href=\"/bilgiler\">Rastgele bir gerçeği görüntüle!</a> <a href=\"/yazı_tura\">Yazı Tura At!</a> <a href=\"/memes\">Rastgele bir meme görüntüle!</a>"
@app.route('/bilgiler')
def get_bilgiler():
    return f'<p>{random.choice(bilgiler)}</p>'

@app.route("/yazı_tura")
def yazı_tura():
    sonuc = random.choice(["YAZI", "TURA"])
    if sonuc == "YAZI":
        resim = url_for('static', filename='yazi.png')
    else:
        resim = url_for('static', filename='tura.png')

    return f'<h1>Sonuç: {sonuc}</h1><img src="{resim}" alt="{sonuc}" width="200">'

@app.route("/memes")
def function_name():
 memes = os.listdir('static/memes')
 meme = random.choice(memes) 
 gorsel = url_for('static', filename=f'memes/{meme}')
 return f'<img src="{gorsel}" alt="Meme" width="400">'
 
app.run(debug=True)
