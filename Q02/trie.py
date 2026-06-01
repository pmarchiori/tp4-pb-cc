class TrieNode:
    def __init__(self):
        # dicionário onde a chave é o caractere e o valor é outro TrieNode
        self.children = {}
        # booleano que indica se este nó representa o fim de uma palavra
        self.is_end = False


class Trie:
    def __init__(self):
        # a raiz da Trie é sempre um nó vazio
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """
        Insere uma palavra na Trie, criando novos nós quando necessário
        """
        current = self.root
        
        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
            
        current.is_end = True

    def search(self, word: str) -> bool:
        """
        Busca uma palavra exata na Trie
        Retorna True apenas se o caminho existir e o último nó for marcado com is_end=True
        """
        if not word:
            return False

        current = self.root
        for char in word:
            if char not in current.children:
                return False
            current = current.children[char]
        
        return current.is_end
    
    def starts_with(self, prefix: str) -> bool:
        """
        Retorna True se existir qualquer palavra na Trie que comece com o prefixo dado.
        Se o prefixo for uma string vazia, considera-se False
        """
        if not prefix:
            return False

        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        return True
    
    def _collect_words(self, node: TrieNode, prefix: str, words_list: list) -> None:
        """
        Coletar todas as palavras a partir de um nó.
        Constrói as strings incrementalmente respeitando o is_end
        """
        if node.is_end:
            words_list.append(prefix)
            
        for char in sorted(node.children.keys()):
            self._collect_words(node.children[char], prefix + char, words_list)

    def get_words_from_prefix(self, prefix: str) -> list:
        """
        Localiza o nó do prefixo e coleta suas palavras.
        Se o prefixo for vazio, coleta a partir da raiz
        """
        current = self.root
        
        for char in prefix:
            if char not in current.children:
                return [] 
            current = current.children[char]
            
        collected = []
        self._collect_words(current, prefix, collected)
        return collected
    
    def autocomplete(self, prefix: str, k: int) -> list:
        """
        Retorna no máximo k sugestões para o prefixo dado,
        ordenadas lexicograficamente.
        """
        all_suggestions = self.get_words_from_prefix(prefix)
        
        return all_suggestions[:k]
    
    def autocorrect(self, word: str) -> str:
        """
        Retorna a própria palavra se ela existir. Caso contrário, retorna a palavra
        da Trie que compartilha o maior prefixo possível. Desempata pela ordem alfabética.
        """
        if not word:
            return ""

        if self.search(word):
            return word

        current = self.root
        longest_prefix = ""
        
        for char in word:
            if char in current.children:
                longest_prefix += char
                current = current.children[char]
            else:
                break 

        if not longest_prefix:
            return ""

        suggestions = self.get_words_from_prefix(longest_prefix)
        return suggestions[0] if suggestions else ""
    
    def remove(self, word: str) -> bool:
        """
        Remove uma palavra da Trie. 
        Retorna True se foi removida com sucesso, False se a palavra não existia.
        """
        def _remove_helper(node, word, depth):
            if depth == len(word):
                if not node.is_end:
                    return False 
                node.is_end = False
                return len(node.children) == 0
            
            char = word[depth]
            if char not in node.children:
                return False 
            
            should_delete_child = _remove_helper(node.children[char], word, depth + 1)
            
            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end
            
            return False
        
        return _remove_helper(self.root, word, 0)

    def list_all_words(self) -> list:
        return self.get_words_from_prefix("")