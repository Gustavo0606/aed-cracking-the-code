def group_anagrams(words: list[str]) -> list[list[str]]:
    anagramas = {}
    for i in words:
        chave = "".join(sorted(i))
        if chave in anagramas:
            anagramas[chave].append(i)
        else:
            anagramas[chave] = [i]
    return list(anagramas.values())
