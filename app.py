from flask import Flask, render_template  # подключаем flask
app = Flask(__name__) # объект app - веб-приложение (name - имя текущего файла, используется для нахождения главного кода)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/catalogue_museum")
def cat_mus():
    return render_template("index_mus_cat.html")

@app.route("/catalogue_PSU")
def cat_psu():
    return render_template("index_psu.html")

@app.route("/catalogue_PSU_VT")
def cat_psu_vt():
    return render_template("index_psu_vt.html")

@app.route("/catalogue_PSU_DC")
def cat_psu_dc():
    return render_template("index_psu_dc.html")

@app.route("/catalogue_PAM")
def cat_pam():
    return render_template("index_pam.html")

@app.route("/catalogue_PSAG")
def cat_psag():
    return render_template("index_psag.html")

@app.route("/catalogue_MM")
def cat_mm():
    return render_template("index_mm.html")

@app.route("/catalogue_CMC")
def cat_cmc():
    return render_template("index_cmc.html")

@app.route("/catalogue_MD")
def cat_md():
    return render_template("index_md.html")

if __name__ == "__main__":
    app.run(debug=True)