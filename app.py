from bs4 import BeautifulSoup
from streamlit.runtime.uploaded_file_manager import UploadedFile
import pandas as pd
import streamlit as st


def get_data_from_xml(xml_text: bytes, file_name: str) -> dict:

    soup = BeautifulSoup(xml_text, "xml")

    comprobante = soup.find("Comprobante")
    timbre_fiscal_digital = soup.find("TimbreFiscalDigital")
    emisor = soup.find("Emisor")

    if comprobante is None:
        raise ValueError(f"No se encontró el tag Comprobante en el XML: {file_name}")

    if timbre_fiscal_digital is None:
        raise ValueError(
            f"No se encontró el tag TimbreFiscalDigital en el XML: {file_name}"
        )

    fecha_de_factura = comprobante.get("Fecha")
    nombre = emisor.get("Nombre")
    fecha_de_timbre = timbre_fiscal_digital.get("FechaTimbrado")
    folio = comprobante.get("Folio")
    total = comprobante.get("Total")
    moneda = comprobante.get("Moneda")

    return {
        "Archivo": file_name,
        "nombre": nombre,
        "Fecha": fecha_de_factura,
        "FechaTimbrado": fecha_de_timbre,
        "Folio": folio,
        "Total": total,
        "Moneda": moneda,
    }


def create_xlsx_from_xmls(files: list[UploadedFile]):

    columnas = [
        "Archivo",
        "nombre",
        "Fecha",
        "FechaTimbrado",
        "Folio",
        "Total",
        "Moneda",
    ]
    facturas_df = pd.DataFrame(columns=columnas)

    for file in files:
        xml_bytes = file.getvalue()
        file_name = file.name

        xml_text = xml_bytes.decode("utf-8-sig", errors="ignore")

        fila = get_data_from_xml(xml_text, file_name)

        facturas_df.loc[len(facturas_df)] = fila

    return facturas_df


def main():
    files = st.file_uploader(
        "Sube tus facturas en XML", accept_multiple_files=True, type=["xml"]
    )

    if files:
        st.text(f"Subiste {len(files)} archivos")
        process = st.button("Procesar facturas")
        if process:
            data_frame = create_xlsx_from_xmls(files)

            st.dataframe(data_frame)

    else:
        st.info("Sube uno o más archivos XML para comenzar.")


if __name__ == "__main__":
    main()
