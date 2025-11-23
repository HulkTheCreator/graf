def criar_grafo():
    """
    Cria e retorna uma matriz de adjacência vazia e uma lista de vértices.
    """
    matriz = []
    vertices = []
    return matriz, vertices


def inserir_vertice(matriz, vertices, vertice):
    """
    Adiciona um novo vértice ao grafo.
    """
    if vertice in vertices:
        print(f"Vértice '{vertice}' já existe.")
        return

    vertices.append(vertice)
    for linha in matriz:
        linha.append(0)
    matriz.append([0] * len(vertices))
    print(f"Vértice '{vertice}' inserido com sucesso.")


def inserir_aresta(matriz, vertices, origem, destino, nao_direcionado=True):
    """
    Adiciona uma aresta entre dois vértices.
    """
    if origem not in vertices:
        inserir_vertice(matriz, vertices, origem)
    if destino not in vertices:
        inserir_vertice(matriz, vertices, destino)

    i = vertices.index(origem)
    j = vertices.index(destino)

    matriz[i][j] = 1
    if nao_direcionado:
        matriz[j][i] = 1
    print(f"Aresta '{origem}' - '{destino}' inserida.")


def remover_vertice(matriz, vertices, vertice):
    """
    Remove um vértice e todas as arestas associadas.
    """
    if vertice not in vertices:
        print(f"Vértice '{vertice}' não existe.")
        return

    idx = vertices.index(vertice)
    matriz.pop(idx)
    for linha in matriz:
        linha.pop(idx)
    vertices.remove(vertice)
    print(f"Vértice '{vertice}' removido com sucesso.")


def remover_aresta(matriz, vertices, origem, destino, nao_direcionado=True):
    """
    Remove uma aresta entre dois vértices.
    """
    if origem not in vertices or destino not in vertices:
        print("Um dos vértices não existe.")
        return

    i = vertices.index(origem)
    j = vertices.index(destino)
    matriz[i][j] = 0
    if nao_direcionado:
        matriz[j][i] = 0
    print(f"Aresta '{origem}' - '{destino}' removida.")


def existe_aresta(matriz, vertices, origem, destino):
    """
    Verifica se existe uma aresta direta entre dois vértices.
    """
    if origem not in vertices or destino not in vertices:
        return False

    i = vertices.index(origem)
    j = vertices.index(destino)
    return matriz[i][j] == 1


def vizinhos(matriz, vertices, vertice):
    if vertice not in vertices:
        print(f"Vértice '{vertice}' não existe.")
        return []

    i = vertices.index(vertice)
    viz = [vertices[j] for j in range(len(vertices)) if matriz[i][j] == 1]
    return viz


def listar_vizinhos(matriz, vertices, vertice):
    viz = vizinhos(matriz, vertices, vertice)
    print(f"Vizinhos de {vertice}: {viz}")


def grau_vertices(matriz, vertices):
    graus = {}
    for i, v in enumerate(vertices):
        grau = sum(matriz[i])  
        graus[v] = grau
    return graus


def percurso_valido(matriz, vertices, caminho):
    for i in range(len(caminho) - 1):
        if not existe_aresta(matriz, vertices, caminho[i], caminho[i + 1]):
            return False
    return True


def exibir_grafo(matriz, vertices):
    print("\nMatriz de Adjacência:")
    print("   ", " ".join(vertices))
    for i, v in enumerate(vertices):
        linha = " ".join(str(x) for x in matriz[i])
        print(f"{v}: {linha}")
    print()

def busca_profundidade(matriz, vertices, inicial):
    if inicial not in vertices:
        print(f"Vértice '{inicial}' não existe no grafo.")
        return []

    pilha = [inicial]      
    visitados = []        

    while pilha:           
        atual = pilha.pop()   

        if atual not in visitados:
            visitados.append(atual)   

            viz = vizinhos(matriz, vertices, atual)

            for v in viz:
                if v not in pilha:             
                    if v not in visitados:     
                        pilha.append(v)        

    return visitados 

def main():
    matriz, vertices = criar_grafo()

    inserir_vertice(matriz, vertices, "A")
    inserir_vertice(matriz, vertices, "B")
    inserir_vertice(matriz, vertices, "C")
    inserir_vertice(matriz, vertices, "D")

    inserir_aresta(matriz, vertices, "A", "B")
    inserir_aresta(matriz, vertices, "B", "C")
    inserir_aresta(matriz, vertices, "C", "D")
    inserir_aresta(matriz, vertices, "A", "D")

    exibir_grafo(matriz, vertices)

    print("\n===== Busca em Profundidade =====")
    dfs = busca_profundidade(matriz, vertices, "A")
    print("DFS a partir de A:", dfs)



if __name__ == "__main__":
    main()
