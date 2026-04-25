from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Запускаем сервер в режиме отладки для автоматического обновления
    app.run(debug=True)