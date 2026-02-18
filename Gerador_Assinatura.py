import os
from tkinter import Tk, filedialog
import openpyxl

def selecionar_arquivo(titulo, filetypes=None):
    root = Tk()
    root.withdraw()
    return filedialog.askopenfilename(title=titulo, filetypes=filetypes)

def selecionar_pasta(titulo):
    root = Tk()
    root.withdraw()
    return filedialog.askdirectory(title=titulo)

def gerar_assinaturas():
    # Selecionar arquivos
    template_path = selecionar_arquivo(
        "Selecione o arquivo HTML do template", 
        [("Arquivos HTML", "*.html;*.htm")]
    )
    if not template_path: return

    excel_path = selecionar_arquivo(
        "Selecione o arquivo Excel com os dados",
        [("Arquivos Excel", "*.xlsx;*.xls")]
    )
    if not excel_path: return

    output_dir = selecionar_pasta("Selecione a pasta de saída")
    if not output_dir: return

    # Carregar template
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
    except Exception as e:
        print(f"Erro ao ler template: {e}")
        return

    # Processar Excel
    try:
        workbook = openpyxl.load_workbook(excel_path)
        sheet = workbook.active

        # Verificar cabeçalhos
        headers = [cell.value for cell in sheet[1]]
        required_headers = ['Nome', 'Sobrenome', 'Cargo']
        
        for header in required_headers:
            if header not in headers:
                print(f"Erro: Coluna '{header}' não encontrada no Excel")
                return

        # Processar linhas
        for row in sheet.iter_rows(min_row=2, values_only=True):
            row_data = dict(zip(headers, row))
            
            nome = str(row_data.get('Nome', '')).strip()
            sobrenome = str(row_data.get('Sobrenome', '')).strip()
            cargo = str(row_data.get('Cargo', '')).strip()

            if not nome or not sobrenome or not cargo:
                print(f"Aviso: Linha incompleta - Nome: {nome}, Sobrenome: {sobrenome}, Cargo: {cargo}")
                continue

            # Substituir no template
            html = template_content
            html = html.replace('{Nome}', nome)
            html = html.replace('{Sobrenome}', sobrenome)
            html = html.replace('{Cargo}', cargo)

            # Salvar arquivo
            filename = f"{nome}_{sobrenome}_{cargo}.html".replace(" ", "_")
            output_path = os.path.join(output_dir, filename)
            
            try:
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(html)
                print(f"Gerado: {filename}")
            except Exception as e:
                print(f"Erro ao salvar {filename}: {e}")

    except Exception as e:
        print(f"Erro no Excel: {e}")
    finally:
        if 'workbook' in locals():
            workbook.close()

    print("\nProcesso concluído!")

if __name__ == "__main__":
    gerar_assinaturas()