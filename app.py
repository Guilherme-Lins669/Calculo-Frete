from flask import Flask, render_template,request
from calculos.frete import calcular_frete

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    
    cep_origem = request.form['cep_origem']
    cep_destino = request.form['cep_destino']

    peso = float(request.form['peso'])
    altura = float(request.form['altura']) 
    largura = float(request.form['largura'])
    comprimento = float(request.form['comprimento'])

    resultado = calcular_frete(
        cep_origem,
        cep_destino,
        peso,
        altura,
        largura,
        comprimento
    )

    return render_template(
    'resultado.html',

    cep_origem=cep_origem,
    cep_destino=cep_destino,
    peso=peso,
    altura=altura,
    largura=largura,
    comprimento=comprimento,

    peso_cubico=resultado['peso_cubico'],
    peso_final=resultado['peso_final'],
    valor_frete=resultado['valor_frete']
)

if __name__ == '__main__':
    app.run(debug=True)