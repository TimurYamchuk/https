from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML-шаблон, який ми будемо відображати
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>HW: Query Parameters</title>
    <style>
        body { font-family: sans-serif; margin: 40px; line-height: 1.6; }
        ul { list-style-type: none; padding: 0; }
        li { margin-bottom: 10px; }
        a { text-decoration: none; color: #007bff; font-weight: bold; }
        .result { background: #f4f4f4; padding: 15px; border-radius: 5px; margin-top: 20px; }
    </style>
</head>
<body>
    <h1>Тестування параметрів запиту</h1>
    <ul>
        <li><a href="/">1. Без параметрів (/)</a></li>
        <li><a href="/?x=10&x=20">2. Масив параметрів (/?x=10&x=20)</a></li>
        <li><a href="/?q=it+step%20%D0%B0%D0%BA%D0%B0%D0%B4%D0%B5%D0%BC%D1%96%D1%8F">3. URL-кодовані параметри (IT Step)</a></li>
    </ul>

    <div class="result">
        <h3>Отримані параметри:</h3>
        <p><strong>Повний Query String:</strong> {{ query_string }}</p>
        <p><strong>Словник параметрів (args):</strong> {{ args }}</p>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    # Отримуємо сирий рядок запиту
    raw_query = request.query_string.decode('utf-8')
    # Отримуємо параметри у вигляді словника (Flask автоматично декодує URL-символи)
    # Користуємося to_dict(flat=False), щоб побачити списки для однакових ключів (як для x=10&x=20)
    args_dict = request.args.to_dict(flat=False)
    
    return render_template_string(HTML_TEMPLATE, query_string=raw_query, args=args_dict)

if __name__ == '__main__':
    print("Сервер запущено! Перейдіть за посиланням http://127.0.0.1:5000")
    app.run(debug=True)