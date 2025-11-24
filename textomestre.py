import unicodedata

def remover_acentos(texto):
    return ''.join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')

def contar_palavras(texto):
    return len(texto.split())

def dedup_linhas(texto):
    return "\n".join(dict.fromkeys(texto.splitlines()))

if __name__ == "__main__":
    print(remover_acentos("ação"))
    print(contar_palavras("um dois tres"))
    print(dedup_linhas("a\na\nb"))
