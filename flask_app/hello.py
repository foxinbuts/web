import os
from flask import Flask, request, redirect, url_for, render_template, flash
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'txt'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGHT'] = 16 * 1024 * 1024 # 16 MB
app.secret_key = 'change-me-to-random-value' # нужен для flash()

def allowed_file(filename: str) -> bool:
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # 1. Проверка что поле есть в запросе
        if 'file' not in request.files:
            flash('Поле файла отсутствует в запросе')
            return redirect(request.url)

        file = request.files['file']

        # 2. Пользователь мог не выбрать файл
        if file.filename == '':
            flash('Файл не выбран')
            return redirect(request.url)

        # 3. Проверка на расширение и сохранение
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(save_path)
            flash(f'Файл "{filename}"  успешно загружен')
            return redirect(url_for('upload_file'))
        else:
            flash('Разрешены только файлы с расширением .txt')
            return redirect(request.url)

    # GET - показываем список уже загруженных файлов
    uploaded = sorted(os.listdir(app.config['UPLOAD_FOLDER']))
    return render_template('index.html', uploaded=uploaded)

if __name__ == '__main__':
    app.run(debug=True)
