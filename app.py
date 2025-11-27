from flask import Flask, render_template, request
from worldata import read_csv, get_countries, parse_numeric

app = Flask(__name__)

VARIABLES = {
    'GDP': 'GDP',
    'Població': 'Population',
    'Esperança de vida': 'Life expectancy',
    'Superfície total': 'Land Area(Km2)'
}

@app.route('/')
def home():
    return render_template('index1.html')

@app.route('/index1', methods=['GET', 'POST'])
def index1():
    data = read_csv()
    countries = get_countries(data)
    country_data = {}
    if request.method == 'POST':
        selected_country = request.form.get('country')
        country_data = next((row for row in data if row['Country'] == selected_country), {})
    return render_template('index1.html', countries=countries, country_data=country_data)

@app.route('/index2', methods=['GET', 'POST'])
def index2():
    data = read_csv()
    result_countries = []
    if request.method == 'POST':
        selected_var = request.form.get('variable')
        min_val = float(request.form.get('min'))
        max_val = float(request.form.get('max'))
        if selected_var in VARIABLES and min_val <= max_val:
            var_key = VARIABLES[selected_var]
            for row in data:
                value = parse_numeric(row.get(var_key, ''))
                if value and min_val <= value <= max_val:
                    result_countries.append(row['Country'])
    return render_template('index2.html', variables=list(VARIABLES.keys()), result_countries=result_countries)


app.run(debug=True)