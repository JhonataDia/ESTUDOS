def media_aprovação(dicionario):
    if not dicionario:
        return 0.0
    aprovados = 0
    for aluno in dicionario.values():
        aprovados += aluno[1]
    
def maior_taxa_reprovação(dicionario):
    if not dicionario:
        return []
    taxa = None
    maiores = []
    for lista, codigo in dicionario.items():
         tax