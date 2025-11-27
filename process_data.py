import pandas as pd
import numpy as np  
import os
import glob
import xml.etree.ElementTree as ET


path_data = '../TCGA-STAD'

def parse_xml(element,dict_data):
    
    tag_name = element.tag.split('}')[-1]

    if len(element) == 0 and element.text and element.text.split():
        dict_data[tag_name] = element.text.strip()

    for child in element:
        parse_xml(child, dict_data)
        
    
    
    
def extrair_dados_cli(caminho):
    """
    Percorre o caminho dos arquivos .xml e extrai os dados clínicos.
    """
    print("Iniciando processo de extração...")
    
    arquivos_xml = glob.glob(os.path.join(caminho,'**/**.xml'), recursive=True)
    
    
    dados_clinicos = []
    
    
    
    for file_path in caminhos:
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()

            dados_paciente = {}
            parse_xml(root, dados_paciente)
            
            if 'patient_id' in dados_paciente:
                patient_id = dados_paciente['patient_id']
            else:
                patient_id = root.findtext('.//patient_id')
            if patient_id:
                dados_paciente['TCGA_Patient_ID'] = patient_id
                dados_clinicos.append(dados_paciente)
        except Exception as e :
            print(f"Erro ao processar o XML{filepath}: {e}")




if "__name__" == "__main__":
    
    dados_clinicos_completos = extrair_dados_cli(path_data)
    
    dados_clinicos_completos.to_csv("tabela_dados_clinicos.csv")
    
                            
            