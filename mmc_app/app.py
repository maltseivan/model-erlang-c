from flask import Flask, request, render_template, redirect, url_for, session 
import math

app = Flask(__name__)
app.secret_key = '12345678'

@app.route('/', methods=['GET', 'POST'])

def index():

    result = session.pop('result', None) # достаем результат из сессии

    if request.method == 'POST':

        lam    = int(request.form.get('lam')) # λ
        mu     = int(request.form.get('mu'))  # mu
        c      = int(request.form.get('c') )  # c

        if mu > lam:
            # конструкция для обработки ошибок, если указать слишком большое значение кол-во серверов, 
            # то питон не справляется при вычислении фаториала и падает с ошибкой
            try:
                U  = lam / (c * mu)
                U_pow_c = U ** c
                fact_c  = math.factorial(c)
                P0 = U_pow_c / (fact_c * (1 - U))
                L  = (lam / (c * (mu - lam)))
                W  = 1 / (c * (mu - lam))
         
                result = {
                    'U':  U,
                    'P0': P0,
                    'L':  L,
                    'W':  W,
                    'state': 'true',
                    'log': '<span class="green">Данные успешно рассчитаны</span>'
                }
            except OverflowError:
                result = {
                    'log': '<span class="red">Ошибка: слишком большое значение "c (количество серверов)"</span>'
                }
        else:
            result = {
                'log': '<span class="red">Значение <b>µ</b> должно быть больше <b>λ</b></span>' 
            }
        
        session['result'] = result 
        return redirect(url_for('index')) 
    
    return render_template('index.html', result=result)

@app.route('/hello')
def hello_world():
    return 'Привет, мир!'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=80)