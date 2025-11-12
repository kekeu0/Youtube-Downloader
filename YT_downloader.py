
from yt_dlp import YoutubeDL

links = []

def baixar_video():

    if not links:
        url = input("Insira a url do video: ")
        if url == "0":
            return
        else:
            baixar_v_func(url)
    else:
        while links:
            for url in links:
                baixar_v_func(url)
                links.remove(url)
                

def baixar_v_func(url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
        'force_overwrite': True,
        'overwrites': True,
        'noplaylist': True,
        'quiet': False,
        'no_warnings': True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download(url)

def baixar_a_func(url):

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'noplaylist': True,
        'quiet': False,
        'no_warnings': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192', 
        }],
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download(url)


def baixar_audio():

    if not links:
        url = input("Insira a url do video: ")
        if url == "0":
            return
        else:
            baixar_a_func(url)
    else:
        while links:
            for url in links:
                baixar_a_func(url)
                links.remove(url)



def adicionar_link():
    link_barra = input("Adicione o link do vídeo: ")
    if link_barra == "0":
        return
    elif link_barra == "2":
        baixar_video()
    elif link_barra == "3":
        baixar_audio()
    else:
        if link_barra != '':
            links.append(link_barra)
            print("Vídeo adicionado para download")
            adicionar_link()
        else:
            print("Adicione um link de vídeo!")
            adicionar_link()



def exibir_menu():
    print("\nBaixador de Vídeos")
    print("0 - Voltar ao menu")
    print("1 - Adicionar link a fila")
    print("2 - Baixar vídeo completo")
    print("3 - Baixar áudio")
    print("4 - Fechar")


while True:
    exibir_menu()
    escolha = input("Digite a opção: ")

    if escolha == "1":
        adicionar_link()
    elif escolha == "2":
        baixar_video()
    elif escolha == "3":
        baixar_audio()
    elif escolha == "4":
        print("Fechando programa... Até")
        break
    else:
        print("Opção ínvalida")


