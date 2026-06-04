import requests
import re

# Variável global para armazenar o HTML bruto
html_raw = ""

def get_html(url):
    global html_raw
    try:
        # Precisamos do .text para pegar a string do HTML
        response = requests.get(url)
        html_raw = response.text
    except Exception as e:
        print(f"Erro ao buscar a URL: {e}")

def parse_html():
    global html_raw
    markdown = ""
    i = 0
    current_href = ""  # Guarda o link atual para quando a tag </a> fechar
    
    # Ciclo caractere por caractere (Máquina de Estados)
    while i < len(html_raw):
        if html_raw[i] == "<":
            # Entrou no modo TAG: Captura tudo até encontrar o ">"
            tag_conteudo = ""
            i += 1
            while i < len(html_raw) and html_raw[i] != ">":
                tag_conteudo += html_raw[i]
                i += 1
            
            # Normaliza para minúsculas para evitar problemas com <A> ou <H1>
            tag_limpa = tag_conteudo.lower().strip()
            
            # --- TRATAMENTO DAS TAGS (A tua lógica do dicionário convertida em regras) ---
            
            # Se for um título H1
            if tag_limpa == "h1":
                markdown += "\n# "
            elif tag_limpa == "/h1":
                markdown += "\n"
                
            # Se for um parágrafo ou quebra de linha
            elif tag_limpa in ("p", "br"):
                markdown += "\n"
                
            # Se for a abertura de um link <a href="...">
            elif tag_limpa.startswith("a "):
                # Usa Regex simples para extrair o link de dentro das aspas do href
                href_match = re.search(r'href=["\'](.*?)["\']', tag_limpa)
                if href_match:
                    current_href = href_match.group(1)
                markdown += "["  # No Markdown, o texto do link começa com [
                
            # Se for o fecho do link </a>
            elif tag_limpa == "/a":
                markdown += f"]({current_href})"  # Fecha o texto e injeta o link salvo
            
            # Qualquer tag que não esteja aqui (ex: <div>, <script>) é ignorada e "apagada"
            
            i += 1  # Pula o ">"
        else:
            # Modo TEXTO: Se não for tag, apenas copia o caractere para o Markdown
            markdown += html_raw[i]
            i += 1
            
    return markdown

