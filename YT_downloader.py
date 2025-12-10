import customtkinter as ctk
from yt_dlp import YoutubeDL

#FrontEnd

ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('YT Downloader')
app.geometry('854x450')
app.grid_columnconfigure((0, 1), weight=1)

cp_yt = ctk.CTkLabel(app, text='YT Downloader', text_color="#9793D0",font=("Hammersmith One", 18, "bold"))
cp_yt.place(x=10, y=5)


cp_url = ctk.CTkEntry(app, width=400, height=35, bg_color="gray",placeholder_text="URL", font=("Inknut Antiqua", 14))
cp_url.grid(row=0, column=0, padx=10, pady=(50, 30))


def printar_list():
    ctk.CTkLabel(list_label, text=cp_url.get(), font=("Inknut Antiqua", 12)).pack(pady=10)
    cp_url.delete(0, ctk.END)

list_label = ctk.CTkScrollableFrame(app, width=462, height=142)
list_label.grid(row=1, column=0, padx=100, pady=10, sticky='ew', columnspan=3)


midias = ["video", "audio"]
tipy_media = ctk.CTkComboBox(app, width=100, height=35,values=midias, font=("Inknut Antiqua", 12))
tipy_media.grid(row=0, column=1, padx=(2, 12),  pady=(50, 30))


btn_add = ctk.CTkButton(app,text='ADICIONAR A FILA', width=126, height=35, fg_color="white", text_color="black", corner_radius=20, font=("Inknut Antiqua", 12), command=printar_list)
btn_add.grid(row=0, column=2, padx=20, pady=(50, 30))


btn_baixar = ctk.CTkButton(app,text='BAIXAR', width=97, height=35, text_color="black", corner_radius=20, fg_color="white",font=("Inknut Antiqua", 12))
btn_baixar.grid(row=2, column=0, padx=350, pady=(20, 30), sticky='ew', columnspan=3)


app.mainloop()#Chama a janela

#BackEnd

# FAZER  UM TRY CATH ! para se der erro continuar

'''
links = []
              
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


def baixar_video():

    if not links:
        url = input("Insira a url do video: ")
        if url == "0":
            return
        else:
            try:
                baixar_v_func(url)
            except:
                print("Ocorreu algum erro! Verifique seu link")
    else:
        while links:
            for url in links:
                try:
                    baixar_v_func(url)
                    links.remove(url)
                except:
                    print("Erro no link do video")
                    links.remove(url)


def baixar_audio():

    if not links:
        url = input("Insira a url do video: ")
        if url == "0":
            return
        else:
            try:
                baixar_a_func(url)
            except:
                print("Ocorreu algum erro! Verifique seu link")
    else:
        while links:
            for url in links:
                try:
                    baixar_a_func(url)
                    links.remove(url)
                except:
                    print("Erro no link do video")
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

'''