
from yt_dlp import YoutubeDL

def exibir_menu():
    print("\nBaixador de Vídeos")
    print("1 - Baixar vídeo completo")
    print("2 - Baixar áudio")
    print("3 - Fechar")


links = []


def baixar_video():

    url = input("Insira a url do video: ")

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
        ydl.download([url])

def baixar_audio():

    url = input("Insira a url do video: ")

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

while True :
    exibir_menu()
    escolha = input("Digite a opção: ")

    if escolha == "1":
        baixar_video()
    elif escolha == "2":
        baixar_audio()
    elif escolha == "3":
        print("Fechando programa... Até")
        break
    else:
        print("Opção ínvalida")