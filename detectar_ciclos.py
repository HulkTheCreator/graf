def criar_grafo():
    matriz = []
    vertices = []
    return matriz, vertices


def inserir_vertice(matriz, vertices, vertice):
    if vertice in vertices:
        print(f"Vértice '{vertice}' já existe.")
        return

    vertices.append(vertice)
    for linha in matriz:
        linha.append(0)
    matriz.append([0] * len(vertices))
    print(f"Vértice '{vertice}' inserido com sucesso.")


def inserir_aresta(matriz, vertices, origem, destino, nao_direcionado=True):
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
        grau = sum(matriz[i])  # soma da linha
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

def detectar_ciclo(matriz, vertices, inicial):
    if inicial not in vertices:
        print(f"Vértice '{inicial}' não existe no grafo.")
        return False

    pilha = [{"vertice": inicial, "pai": None}]    
    visitados = []                                  

    while pilha:                                     
        item = pilha.pop()                           
        atual = item["vertice"]
        pai = item["pai"]

        if atual not in visitados:
            visitados.append(atual)                  

            viz = vizinhos(matriz, vertices, atual)

            for v in viz:

                esta_na_pilha = any( elem["vertice"] == v for elem in pilha )

                if not esta_na_pilha and v not in visitados:
                    pilha.append({"vertice": v, "pai": atual})  
                else:
                    if v != pai:
                        print(f"Ciclo detectado! ({atual} → {v})")
                        return True

    print("Nenhum ciclo foi detectado.")
    return False


def main():
    matriz, vertices = criar_grafo()

    # Inserir vértices
    inserir_vertice(matriz, vertices, "A")
    inserir_vertice(matriz, vertices, "B")
    inserir_vertice(matriz, vertices, "C")
    inserir_vertice(matriz, vertices, "D")

    # Inserir arestas
    inserir_aresta(matriz, vertices, "A", "B")
    inserir_aresta(matriz, vertices, "B", "C")
    inserir_aresta(matriz, vertices, "C", "A")

    exibir_grafo(matriz, vertices)

    # Verificar existência de aresta
    print("Existe aresta A-C?", existe_aresta(matriz, vertices, "A", "C"))
    print("Existe aresta A-B?", existe_aresta(matriz, vertices, "A", "B"))

    # Listar vizinhos
    listar_vizinhos(matriz, vertices, "B")

    # Grau dos vértices
    graus = grau_vertices(matriz, vertices)
    print("Graus dos vértices:", graus)

    # Verificar percurso
    caminho = ["A", "B", "C"]
    print("Percurso A-B-C é válido?", percurso_valido(matriz, vertices, caminho))


    exibir_grafo(matriz, vertices)

    print("\n===== Detecção de Ciclos =====")
    detectar_ciclo(matriz, vertices, "A")





if __name__ == "__main__":
    main()
