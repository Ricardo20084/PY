# FEItv - plataforma de videos
# trabalho de python

import json
import os

ARQ_USUARIOS = "usuarios.txt"
ARQ_VIDEOS = "videos.txt"

# catalogo inicial pra primeira execucao
videos_iniciais = {
    "1": {"nome": "A Origem", "diretor": "Christopher Nolan", "ano": 2010, "genero": "Ficção", "curtidas": 11, "link": "https://www.youtube.com/watch?v=R_VX0z01uXQ"},
    "2": {"nome": "O Senhor dos Anéis", "diretor": "Peter Jackson", "ano": 2001, "genero": "Fantasia", "curtidas": 15, "link": "https://www.youtube.com/watch?v=V75dMMIW2B4"},
    "3": {"nome": "Breaking Bad", "diretor": "Vince Gilligan", "ano": 2008, "genero": "Série/Drama", "curtidas": 25, "link": "https://www.youtube.com/watch?v=HhesaQXLuRY"},
    "4": {"nome": "Matrix", "diretor": "Wachowskis", "ano": 1999, "genero": "Ficção", "curtidas": 30, "link": "https://www.youtube.com/watch?v=vKQi3bBA1y8"},
    "5": {"nome": "Interstellar", "diretor": "Christopher Nolan", "ano": 2014, "genero": "Ficção", "curtidas": 70, "link": "https://www.youtube.com/watch?v=zSWdZVtXT7E"},
}


def carregar(arquivo, padrao):
    if not os.path.exists(arquivo):
        salvar(arquivo, padrao)
        return padrao
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        # arquivo bugado, recomeca do zero
        print(f"deu ruim ao ler {arquivo}, voltando pro padrao")
        return padrao


def salvar(arquivo, dados):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def cadastrar(usuarios):
    print("\n-- cadastro --")
    nome = input("como quer ser chamado? ").strip()

    if not nome:
        print("nome vazio, tenta de novo")
        return
    if nome in usuarios:
        print("ja tem alguem usando esse nome")
        return

    senha = input("cria uma senha: ").strip()
    # TODO: validar tamanho minimo da senha depois

    usuarios[nome] = {"senha": senha, "playlists": {}}
    salvar(ARQ_USUARIOS, usuarios)
    print(f"pronto {nome}, ta dentro")


def login(usuarios):
    print("\n-- login --")
    nome = input("usuario: ").strip()
    if nome not in usuarios:
        print("nao achei esse usuario")
        return None

    senha = input("senha: ").strip()
    if usuarios[nome]["senha"] != senha:
        print("senha errada")
        return None

    print(f"bem vindo de volta, {nome}")
    return nome


def mostrar_video(vid_id, info):
    print(f"  [{vid_id}] {info['nome']} ({info['ano']})")
    print(f"      diretor: {info['diretor']}  |  genero: {info['genero']}")
    print(f"      {info['curtidas']} curtidas")
    print(f"      {info['link']}")
    print("      " + "-" * 35)


def buscar(videos):
    termo = input("\nbuscar (titulo, diretor ou genero): ").strip().lower()
    if not termo:
        return

    achou = False
    for vid_id, info in videos.items():
        if termo in info["nome"].lower() or termo in info["diretor"].lower() or termo in info["genero"].lower():
            mostrar_video(vid_id, info)
            achou = True

    if not achou:
        print("nada encontrado")


def curtir(videos):
    print()
    for vid_id, info in videos.items():
        print(f"[{vid_id}] {info['nome']} - {info['curtidas']} curtidas")

    vid_id = input("\nID do video (0 pra cancelar): ").strip()
    if vid_id == "0":
        return False
    if vid_id not in videos:
        print("ID invalido")
        return False

    acao = input("C pra curtir / D pra descurtir: ").strip().upper()

    if acao == "C":
        videos[vid_id]["curtidas"] += 1
        print(f"curtiu '{videos[vid_id]['nome']}'")
        return True

    if acao == "D":
        if videos[vid_id]["curtidas"] == 0:
            print("ja ta em zero, nao da pra descurtir mais")
            return False
        videos[vid_id]["curtidas"] -= 1
        print("descurtido")
        return True

    print("opcao invalida")
    return False


def playlists(user, usuarios, videos):
    dados = usuarios[user]

    while True:
        print(f"\n-- playlists de {user} --")
        print("1 - ver minhas playlists")
        print("2 - criar playlist")
        print("3 - adicionar video")
        print("4 - remover video")
        print("5 - excluir playlist")
        print("6 - voltar")

        op = input("> ").strip()

        if op == "1":
            if not dados["playlists"]:
                print("voce ainda nao tem playlist nenhuma")
                continue
            for nome_pl, lista in dados["playlists"].items():
                print(f"\n# {nome_pl}")
                if not lista:
                    print("  (vazia)")
                    continue
                for v_id in lista:
                    if v_id in videos:
                        print(f"  - {videos[v_id]['nome']}")

        elif op == "2":
            novo = input("nome da playlist: ").strip()
            if not novo:
                print("precisa de um nome")
            elif novo in dados["playlists"]:
                print("ja existe uma playlist com esse nome")
            else:
                dados["playlists"][novo] = []
                salvar(ARQ_USUARIOS, usuarios)
                print(f"playlist '{novo}' criada")

        elif op == "3":
            pl = input("nome da playlist: ").strip()
            if pl not in dados["playlists"]:
                print("playlist nao existe")
                continue
            vid = input("ID do video: ").strip()
            if vid not in videos:
                print("video nao existe")
                continue
            if vid in dados["playlists"][pl]:
                print("esse video ja ta na playlist")
                continue
            dados["playlists"][pl].append(vid)
            salvar(ARQ_USUARIOS, usuarios)
            print(f"adicionado em '{pl}'")

        elif op == "4":
            pl = input("nome da playlist: ").strip()
            if pl not in dados["playlists"]:
                print("playlist nao existe")
                continue
            vid = input("ID do video: ").strip()
            if vid not in dados["playlists"][pl]:
                print("esse video nao ta na playlist")
                continue
            dados["playlists"][pl].remove(vid)
            salvar(ARQ_USUARIOS, usuarios)
            print("removido")

        elif op == "5":
            pl = input("playlist pra apagar: ").strip()
            if pl not in dados["playlists"]:
                print("nao achei")
                continue
            confirma = input(f"tem certeza que quer apagar '{pl}'? (s/n): ").strip().lower()
            if confirma != "s":
                print("ok, deixei como ta")
                continue
            del dados["playlists"][pl]
            salvar(ARQ_USUARIOS, usuarios)
            print("apagado")

        elif op == "6":
            break
        else:
            print("opcao invalida")


def painel(user, usuarios, videos):
    while True:
        print(f"\n=== FEITV - {user} ===")
        print("1 - buscar videos")
        print("2 - curtir / descurtir")
        print("3 - minhas playlists")
        print("4 - sair")

        op = input("> ").strip()

        if op == "1":
            buscar(videos)
        elif op == "2":
            mudou = curtir(videos)
            if mudou:
                salvar(ARQ_VIDEOS, videos)
        elif op == "3":
            playlists(user, usuarios, videos)
        elif op == "4":
            print(f"ate mais {user}")
            break
        else:
            print("opcao invalida")


def main():
    usuarios = carregar(ARQ_USUARIOS, {})
    videos = carregar(ARQ_VIDEOS, videos_iniciais)

    while True:
        print("\n=== FEITV ===")
        print("1 - login")
        print("2 - cadastrar")
        print("3 - sair")

        op = input("> ").strip()

        if op == "1":
            user = login(usuarios)
            if user:
                painel(user, usuarios, videos)
        elif op == "2":
            cadastrar(usuarios)
        elif op == "3":
            print("falou")
            break
        else:
            print("opcao invalida")


if __name__ == "__main__":
    main()
