from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h2>Студент: Михаил</h2>
    <h3>Группа: 11/1-РПО-23/2-72</h3>
    <h3>Предмет: Облачные технологии и использование Microsoft Azure при разработке приложений</h3>
    <p><a href="/time">Посмотретьвремя</a></p>
    """

@app.route('/time')
def show_time():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"<h2>Время: {now}</h2><br><a href='/'>Назад</a>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)