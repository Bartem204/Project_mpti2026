from flask import Flask, render_template
import json
import os

app = Flask(__name__)

MUSEUMS = {
    "psu": "ПГНИУ",
    "pam": "МПД",
    "psag": "ПГХГ",
    "mm": "ДМ",
    "cmc": "ДМЦ",
    "md": "МД"
}

def get_filtered_objects(museum_id=None, obj_type=None):
    file_path = os.path.join(app.root_path, 'data', 'objects.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    if museum_id:
        data = [item for item in data if item.get('museum_id') == museum_id]
    if obj_type:
        data = [item for item in data if item.get('type') == obj_type]

    return data

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/catalogue_museum")
def cat_mus():
    return render_template("index_mus_cat.html")

@app.route("/catalogue_virtual_tour")
def cat_vt():
    objects = get_filtered_objects(obj_type="vt")
    return render_template("index_vt_cat.html", objects=objects)

@app.route("/catalogue_digital_copy")
def cat_dc():
    objects = get_filtered_objects(obj_type="dc")
    return render_template("index_dc_cat.html", objects=objects)

@app.route("/catalogue_PSU")
def cat_psu():
    return render_template("index_psu.html")

@app.route("/catalogue_PSU_VT")
def cat_psu_vt():
    objects = get_filtered_objects(museum_id="psu", obj_type="vt")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["psu"], current_endpoint="cat_psu_vt")

@app.route("/catalogue_PSU_DC")
def cat_psu_dc():
    objects = get_filtered_objects(museum_id="psu", obj_type="dc")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["psu"], current_endpoint="cat_psu_dc")

@app.route("/catalogue_PAM")
def cat_pam():
    objects = get_filtered_objects(museum_id="pam")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["pam"], current_endpoint="cat_pam")

@app.route("/catalogue_PSAG")
def cat_psag():
    objects = get_filtered_objects(museum_id="psag")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["psag"], current_endpoint="cat_psag")

@app.route("/catalogue_MM")
def cat_mm():
    objects = get_filtered_objects(museum_id="mm")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["mm"], current_endpoint="cat_mm")

@app.route("/catalogue_CMC")
def cat_cmc():
    objects = get_filtered_objects(museum_id="cmc")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["cmc"], current_endpoint="cat_cmc")

@app.route("/catalogue_MD")
def cat_md():
    objects = get_filtered_objects(museum_id="md")
    return render_template("catalogue.html", objects=objects, museum_name=MUSEUMS["md"], current_endpoint="cat_md")

if __name__ == "__main__":
    app.run(debug=True)