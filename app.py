from flask import Flask, jsonify, request
import pandas as pd
import os
import json
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

app = Flask(__name__)

JSON_PATH = os.path.join(os.path.dirname(__file__), "datos.json")


def cargar_datos():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def generar_excel(datos):
    df = pd.DataFrame(datos)

    ruta = os.path.join(os.path.dirname(__file__), "votantes.xlsx")
    df.to_excel(ruta, index=False)

    # Cargar archivo para aplicar estilos
    wb = load_workbook(ruta)
    ws = wb.active

    # Estilo encabezado
    header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    center_align = Alignment(horizontal="center", vertical="center")

    # Bordes
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    # Aplicar estilos a encabezados
    for col in ws[1]:
        col.fill = header_fill
        col.font = header_font
        col.alignment = center_align
        col.border = thin_border

    # Ajustar ancho de columnas automáticamente
    for column in ws.columns:
        max_length = 0
        col_letter = column[0].column_letter

        for cell in column:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except:
                pass

        ws.column_dimensions[col_letter].width = max_length + 2

    # Aplicar bordes y alineación a todo
    for row in ws.iter_rows():
        for cell in row:
            cell.border = thin_border
            cell.alignment = Alignment(vertical="center")

    wb.save(ruta)
    return ruta


@app.route("/", methods=["GET"])
def home():
    datos = cargar_datos()
    ruta = generar_excel(datos)
    return jsonify({
        "mensaje": "Archivo Excel generado correctamente",
        "archivo": ruta,
        "total": len(datos)
    })


@app.route("/", methods=["POST"])
def home_post():
    body = request.get_json(silent=True)
    if not body or not isinstance(body, list):
        return jsonify({"error": "Se esperaba un JSON con una lista de votantes"}), 400
    ruta = generar_excel(body)
    return jsonify({
        "mensaje": "Archivo Excel generado correctamente",
        "archivo": ruta,
        "total": len(body)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)