from trie import Trie 

def run_tests():
    trie = Trie()

    # inserção de 100 palavras variadas para exemplo
    common_pt_words = [
        "casa", "trabalho", "escola", "amigo", "família", "dinheiro", "tempo", "cidade", "comida", "água",
        "música", "filme", "livro", "jogo", "viagem", "carro", "estrada", "praia", "chuva", "sol",
        "noite", "manhã", "semana", "mês", "ano", "criança", "jovem", "pessoa", "homem", "mulher",
        "cachorro", "gato", "computador", "celular", "internet", "mensagem", "foto", "vídeo", "problema", "solução",
        "ideia", "pergunta", "resposta", "verdade", "mentira", "felicidade", "tristeza", "medo", "coragem", "esperança",
        "sonho", "objetivo", "sucesso", "fracasso", "mudança", "oportunidade", "futuro", "passado", "presente", "saúde",
        "doença", "remédio", "exercício", "futebol", "treino", "campeonato", "vitória", "derrota", "professor", "aluno",
        "faculdade", "prova", "estudo", "emprego", "empresa", "cliente", "reunião", "projeto", "sistema", "programa",
        "código", "aplicativo", "tecnologia", "energia", "natureza", "floresta", "animal", "planeta", "universo", "história",
        "cultura", "idioma", "arte", "pintura", "desenho", "dança", "festa", "aniversário", "restaurante", "mercado"
    ]

    print("Teste 1 -> Inserção de Palavras")
    for word in common_pt_words:
        trie.insert(word)
    print(f"Total de {len(common_pt_words)} palavras inseridas com sucesso.")

    print("\nTeste 2 -> Trie Search (Busca Exata)")
    print(f"Busca por 'tecnologia' (palavra existe na Trie): {trie.search('tecnologia')}")
    print(f"Busca por 'abacate' (palavra não existe na Trie): {trie.search('abacate')}")
    print(f"Busca por 'tec' (esperado False - é prefixo, não palavra): {trie.search('tec')}")

    print("\nTeste 3 -> Autocompletar (limite k=3)")
    test_prefix = "co"
    print(f"Sugestões para o prefixo '{test_prefix}': {trie.autocomplete(test_prefix, 3)}")

    print("\nTeste 4 -> Autocorreção")
    wrong_word1 = "tecnolojia"
    wrong_word2 = "menssagem"
    print(f"Corrigindo '{wrong_word1}': {trie.autocorrect(wrong_word1)}")
    print(f"Corrigindo '{wrong_word2}': {trie.autocorrect(wrong_word2)}")

    print("\nTeste 5 -> Remover Palavras")
    print(f"Buscando 'internet' antes da remoção: {trie.search('internet')}")
    removed = trie.remove('internet')
    print(f"Ação de remover 'internet'")
    print(f"Buscando 'internet' após remoção: {trie.search('internet')}")

    print("\nTeste 6 -> Listar Palavras")
    all_words = trie.list_all_words()
    print(f"Total de palavras atualmente na Trie (esperado 99): {len(all_words)}")
    print(f"Amostra das primeiras 10 palavras listadas em ordem alfabética:")
    print(all_words[:10])

if __name__ == "__main__":
    run_tests()