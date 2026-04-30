import os
import shutil

def organizar_pasta(caminho_pasta):
    # Dicionário que mapeia as extensões para os nomes das pastas
    extensoes = {
        'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
        'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx'],
        'Videos': ['.mp4', '.mov', '.avi'],
        'Musicas': ['.mp3', '.wav'],
        'Compactados': ['.zip', '.rar', '.7z'],
        'Executaveis': ['.exe', '.msi']
    }

    # Muda o diretório de trabalho para a pasta alvo
    if not os.path.isdir(caminho_pasta):
        print("Caminho inválido!")
        return

    os.chdir(caminho_pasta)

    # Percorre os arquivos na pasta
    for arquivo in os.listdir():
        # Ignora se for uma pasta
        if os.path.isdir(arquivo):
            continue

        nome, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()

        # Verifica em qual categoria a extensão se encaixa
        movido = False
        for pasta, lista_extensoes in extensoes.items():
            if extensao in lista_extensoes:
                # Cria a pasta se não existir
                if not os.path.exists(pasta):
                    os.makedirs(pasta)
                
                # Move o arquivo
                shutil.move(arquivo, os.path.join(pasta, arquivo))
                print(f"Movido: {arquivo} -> {pasta}/")
                movido = True
                break
        
        # Se a extensão não estiver no dicionário, move para 'Outros'
        if not movido and extensao != "":
            if not os.path.exists('Outros'):
                os.makedirs('Outros')
            shutil.move(arquivo, os.path.join('Outros', arquivo))
            print(f"Movido: {arquivo} -> Outros/")

if __name__ == "__main__":
    diretorio = input("Digite o caminho da pasta que deseja organizar: ")
    organizar_pasta(diretorio)
