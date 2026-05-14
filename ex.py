import json
import os

ARQUIVO_USUARIOS = 'usuarios.txt'
ARQUIVO_VIDEOS = 'videos.txt'

VIDEOS_INICIAIS = {
    "1": {"nome": "A Origem", "diretor": "Christopher Nolan", "ano": 2010, "genero": "Ficção", "curtidas": 11, "link": "https://www.youtube.com/watch?v=R_VX0z01uXQ"},
    "2": {"nome": "O Senhor dos Anéis", "diretor": "Peter Jackson", "ano": 2001, "genero": "Fantasia", "curtidas": 15, "link": "https://www.youtube.com/watch?v=V75dMMIW2B4"},
    "3": {"nome": "Breaking Bad", "diretor": "Vince Gilligan", "ano": 2008, "genero": "Série/Drama", "curtidas": 25, "link": "https://www.youtube.com/watch?v=HhesaQXLuRY"},
    "4": {"nome": "Matrix", "diretor": "Wachowskis", "ano": 1999, "genero": "Ficção", "curtidas": 30, "link": "https://www.youtube.com/watch?v=vKQi3bBA1y8"},
    "5": {"nome": "Interstellar", "diretor": "Christopher Nolan", "ano": 2014, "genero": "Ficção", "curtidas": 70, "link": "https://www.youtube.com/watch?v=zSWdZVtXT7E"}
}


def carregar_dados(pasta, normal):
   
    if not os.path.exists(pasta):
        salvar_dados(pasta, normal)
        return normal
    try:
        with open(pasta, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f" {pasta} parece corrompido. Criando um novo...")
        return normal

def salvar_dados(pasta, dados):
   
    with open(pasta, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def cadastrar_usuario(usuarios):
    print("\n--- Cadastro de Novo Usuário ---")
    nome = input("Digite como quer ser chamado: ").strip()
    if not nome:
        print("Precisa ter um nome. Vamos tentar novamente")
        return
    if nome in usuarios:
        print("Esse nome já está em uso.")
        return
    senha = input("Crie uma senha: ").strip()
    usuarios[nome] = {
        "senha": senha,
        "playlists": {}
    }
    salvar_dados(ARQUIVO_USUARIOS, usuarios)
    print(f"Usuário '{nome}' cadastrado com sucesso. Seja bem-vindo!")
def fazer_login(usuarios):
    print("\n--- Login ---")
    nome = input("Seu nome de usuário: ").strip()
    if nome not in usuarios:
        print(" Usuário não encontrado.")
        return None 
    senha = input("Sua senha: ").strip()
    if usuarios[nome]["senha"] == senha:
        print(f" Login efetuado com sucesso! ], {nome}!")
        return nome
    else:
        print(" Senha incorreta. Tente novamente.")
        return None

def exibir_video(video_id, info):
   
    print(f" [ID: {video_id}] {info['nome']} ({info['ano']})")
    print(f"     Diretor: {info['diretor']} |  Gênero: {info['genero']}")
    print(f"     Curtidas: {info['curtidas']} |  Link: {info['link']}")
    print("    " + "-"*40)

def buscar_videos(videos):
    print("\n---  Busca de Vídeos ---")
    termo = input("O que você quer assistir hoje? (Digite título, diretor ou gênero): ").strip().lower()
    
    encontrados = False
    print("\n--- Resultados da Busca ---")
    for vid_id, info in videos.items():
        if (termo in info['nome'].lower() or 
            termo in info['diretor'].lower() or 
            termo in info['genero'].lower()):
            exibir_video(vid_id, info)
            encontrados = True
            
    if not encontrados:
        print("não encontramos nenhum vídeo com esse termo.")

def curtir_descurtir_video(videos):
    print("\n---  Curtir ou  Descurtir ---")
    for vid_id, info in videos.items():
        print(f"[ID: {vid_id}] {info['nome']} - {info['curtidas']} curtidas")
        
    vid_id = input("\nDigite o ID do vídeo (ou '0' para cancelar): ").strip()
    if vid_id == '0' or vid_id not in videos:
        print("Voltando ao menu anterior...")
        return False
        
    acao = input("Digite 'C' para curtir ou 'D' para descurtir: ").strip().upper()
    
    if acao == 'C':
        videos[vid_id]['curtidas'] += 1
        print(f"Você curtiu '{videos[vid_id]['nome']}'!")
        return True
    elif acao == 'D':
        if videos[vid_id]['curtidas'] > 0:
            videos[vid_id]['curtidas'] -= 1
            print(f" Você descurtiu '{videos[vid_id]['nome']}'.")
        else:
            print(" Este vídeo já tem 0 curtidas.")
        return True
    else:
        print(" Opção inválida. Digite apenas 'C' ou 'D'.")
        return False

def gerenciar_playlists(usuario_logado, usuarios, videos):
    user_data = usuarios[usuario_logado]
    
    while True:
        print(f"\n---  Playlists de {usuario_logado} ---")
        print("1. Ver minhas playlists")
        print("2. Criar nova playlist")
        print("3. Adicionar vídeo a uma playlist")
        print("4. Remover vídeo de uma playlist")
        print("5. Excluir uma playlist")
        print("6. Voltar ao menu principal")
        
        escolha = input("O que você quer fazer? Escolha uma opção: ").strip()
        
        if escolha == '1':
            if not user_data["playlists"]:
                print(" Você ainda não tem nenhuma playlist. Gostaria de criar uma?")
            else:
                for nome_pl, lista_vids in user_data["playlists"].items():
                    print(f"\n Playlist: {nome_pl}")
                    if not lista_vids:
                        print("(Vazia)")
                    else:
                        for v_id in lista_vids:
                            if v_id in videos:
                                print(f"   - {videos[v_id]['nome']}")
                                
        elif escolha == '2':
            nome_pl = input("nome da sua nova playlist? ").strip()
            if not nome_pl:
                print("precisa do seu nome.")
            elif nome_pl in user_data["playlists"]:
                print("Você já tem uma playlist com esse nome. Tente outro nome.")

            else:
                user_data["playlists"][nome_pl] = []
                salvar_dados(ARQUIVO_USUARIOS, usuarios)
                print(f" Playlist '{nome_pl}' criada com sucesso!")          
        elif escolha == '3':
            nome_pl = input("Digite o nome da playlist: ").strip()
            if nome_pl in user_data["playlists"]:
                vid_id = input("Digite o ID do vídeo para adicionar: ").strip()
                if vid_id in videos:
                    if vid_id not in user_data["playlists"][nome_pl]:
                        user_data["playlists"][nome_pl].append(vid_id)
                        salvar_dados(ARQUIVO_USUARIOS, usuarios)
                        print(f" Vídeo '{videos[vid_id]['nome']}' adicionado à playlist '{nome_pl}'!")
                    else:
                        print(" Esse vídeo já está na playlist.")
                else:
                    print(" ID do vídeo não encontrado.")
            else:
                print(" Playlist não encontrada.")        
        elif escolha == '4':
            nome_pl = input("Digite o nome da playlist: ").strip()
            if nome_pl in user_data["playlists"]:
                vid_id = input("Digite o ID do vídeo que deseja remover: ").strip()
                if vid_id in user_data["playlists"][nome_pl]:
                    user_data["playlists"][nome_pl].remove(vid_id)
                    salvar_dados(ARQUIVO_USUARIOS, usuarios)
                    print(f" Vídeo removido da playlist '{nome_pl}'.")
                else:
                    print("Esse vídeo não está na playlist.")
            else:
                print("Playlist não encontrada.")
                
        elif escolha == '5':
            nome_pl = input("Digite o nome da playlist que deseja apagar: ").strip()
            if nome_pl in user_data["playlists"]:
                del user_data["playlists"][nome_pl]
                salvar_dados(ARQUIVO_USUARIOS, usuarios)
                print(f" Playlist '{nome_pl}' excluída.")
            else:
                print("Playlist não encontrada.")
                
        elif escolha == '6':
            print("Voltando...")
            break
        else:
            print("Opção inválida, tente novamente.")

def painel_usuario(usuario_logado, usuarios, videos):
    while True:
        print(f"\n" + "="*40)
        print(f" BEM-VINDO AO FEITV - {usuario_logado.upper()} ")
        print("="*40)
        print("1.  Buscar vídeos")
        print("2.  Curtir / Descurtir vídeo")
        print("3.  Gerenciar Playlists")
        print("4.  Sair / Logout")
        
        escolha = input("Onde vamos hoje? ").strip()
        
        if escolha == '1':
            buscar_videos(videos)
        elif escolha == '2':
            teve_mudanca = curtir_descurtir_video(videos)
            if teve_mudanca:
                salvar_dados(ARQUIVO_VIDEOS, videos)
        elif escolha == '3':
            gerenciar_playlists(usuario_logado, usuarios, videos)
        elif escolha == '4':
            print(f" {usuario_logado}! Foi bom ter você aqui.")
            break
        else:
            print("não entendi. Escolha uma opção de 1 a 4.")

def menu_principal():
    usuarios = carregar_dados(ARQUIVO_USUARIOS, {})
    videos = carregar_dados(ARQUIVO_VIDEOS, VIDEOS_INICIAIS)
    
    while True:
        print("\n" + "="*40)
        print("  FEITV - SUA PLATAFORMA DE VÍDEOS  ")
        print("="*40)
        print("1. Fazer Login")
        print("2. Cadastrar-se")
        print("3. Encerrar sistema")
        
        escolha = input("Escolha uma opção: ").strip()
        
        if escolha == '1':
            usuario_logado = fazer_login(usuarios)
            if usuario_logado:
                painel_usuario(usuario_logado, usuarios, videos)
        elif escolha == '2':
            cadastrar_usuario(usuarios)
        elif escolha == '3':
            print("Encerrando o FEItv...")
            break
        else:
            print(" Opção inválida. Escolha 1, 2 ou 3.")

if __name__ == "__main__":
    menu_principal()