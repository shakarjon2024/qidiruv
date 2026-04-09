from flask import Flask, render_template

app = Flask(__name__)


@app.route('/mahsulot/qidir/<nom>')
def mahsulot_qidir(nom):
    mahsulotlar = ["Noutbuk", "Telefon", "Planshet", "Qulaqchin", "Kamera"]
    for i, m in enumerate(mahsulotlar):
        if m.lower() == nom.lower():
            return f"{m} - {i}"
    return 'Mahsulot topilmadi'



if __name__ == '__main__':
    app.run(debug=True)


































































  
