from flask import Flask, render_template, redirect, request, g
import requests
import sqlite3


def ligar_banco():
    banco = g.database = sqlite3.connect('API-Imagens.db')
    return banco


API_KEY = 'live_zKLLX3P1YQ7hx8pMEQU7bIrLbNjxXdknzCWR5YTZtCX5XDbwnsGWX7tLQmDxddj4'
BASE_URL = 'https://api.thecatapi.com/v1/images/search'

app = Flask(__name__)


@app.route('/')
def home():  # put application's code here
    return render_template('index.html', Titulo = 'API Imagens')

@app.route('/cadastro')
def cadastro():
    acesso = {'x-api-key': API_KEY}
    solicitacao = requests.get(BASE_URL, headers=acesso)
    dados = solicitacao.json()
    imagemdogato = dados[0]['url']
    return render_template('cadastro.html',Titulo="API Imagens", imagem = imagemdogato)



@app.route('/galeria')
def galeria():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('SELECT Descricao, Imagem FROM ImagensAPI')
    imagens = cursor.fetchall()
    return render_template('galeria.html', Titulo = 'API Imagens', imagensbd = imagens)


@app.route('/criar', methods = ['POST'])
def criar():
    imagem = request.form['url']
    descricao = request.form['descricao']
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('INSERT INTO ImagensAPI (Descricao, Imagem)'
                   'VALUES(?,?);'
                   '', (descricao, imagem))
    banco.commit()
    return redirect('/cadastro')


if __name__ == '__main__':
    app.run()
