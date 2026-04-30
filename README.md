# 📂 Organizador Automatizado

Um utilitário em Python desenvolvido para automatizar a organização de diretórios bagunçados, movendo arquivos para pastas categorizadas com base em suas extensões.

## 🎯 Objetivo
O projeto visa resolver o problema comum de acúmulo de arquivos desordenados em pastas como "Downloads" ou "Desktop", economizando tempo e melhorando a produtividade do usuário.



## 🚀 Funcionalidades
- **Mapeamento Automático:** Identifica tipos de arquivos (Imagens, Documentos, Vídeos, etc.).
- **Criação Inteligente:** Cria as subpastas automaticamente apenas se houver arquivos para elas.
- **Tratamento de "Outros":** Move arquivos com extensões desconhecidas para uma pasta genérica, garantindo 100% de organização.
- **Normalização:** Converte extensões para minúsculas para evitar erros de duplicidade.

## 🛠️ Tecnologias e Bibliotecas
- **Python** Linguagem principal.
- **Biblioteca `os`:** Utilizada para navegação no sistema de arquivos e manipulação de caminhos.
- **Biblioteca `shutil`:** Utilizada para a operação de movimentação segura de arquivos.

## 📂 Como funciona a lógica?
O script utiliza um dicionário de mapeamento onde as chaves são os nomes das pastas destino e os valores são listas de extensões permitidas. Ao ser executado:
1. O script lê o diretório fornecido.
2. Separa o nome da extensão de cada arquivo.
3. Verifica a compatibilidade no dicionário.
4. Realiza a movimentação física do arquivo para a subpasta correspondente.


--------------------

👨‍💻 Desenvolvedor
<table style="border: none;">
<tr>
<td align="center">
<a href="#">
<img src="https://github.com/alvesthzin-art.png" width="100px;" alt="Avatar"/><br />
<sub><b>@alvesthzin-art</b></sub>
</a>
</td>
