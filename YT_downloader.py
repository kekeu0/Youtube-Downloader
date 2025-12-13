import customtkinter as ctk
from yt_dlp import YoutubeDL

#BackEnd

links = []
midia = []
links_label = []
              
def baixar_v_func(url):
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4', #cop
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


def baixar():
    if not links:
        if tipy_media.get() == "audio":
            baixar_a_func(cp_url.get())
            cp_url.delete(0, ctk.END)
        else:
            baixar_v_func(cp_url.get())
            cp_url.delete(0, ctk.END)
    else:
        while links:
            for url, md, in zip(links, midia):
                if md == "video":
                    try:
                        baixar_v_func(url)
                        links.remove(url)
                        midia.remove(md)
                        
                    except:
                        print("Erro no link do video", url)
                        links.remove(url)
                        midia.remove(md)
                else:
                    try:
                        baixar_a_func(url)
                        links.remove(url)
                        midia.remove(md)
                    except:
                        print("Erro no link do audio", url)
                        links.remove(url)
                        midia.remove(md)

        for lbl in links_label:
            lbl.destroy() 
        links_label.clear() #copilot

def adicionar_link():
    if cp_url.get() != '':
        links.append(cp_url.get())
        midia.append(tipy_media.get())
        print("Vídeo adicionado para download")
       # adicionar_link()
    else:
        print("Adicione um link de vídeo!")
        # adicionar_link()

#FrontEnd

ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('YT Downloader')
app.geometry('854x450')
app.grid_columnconfigure((0, 1), weight=1)

cp_yt = ctk.CTkLabel(app, text='YT Downloader', text_color="#9793D0",font=("Hammersmith One", 18, "bold"))
cp_yt.place(x=10, y=5)

# Campo de entrada do link
cp_url = ctk.CTkEntry(app, width=400, height=35, bg_color="#242424",placeholder_text="URL", corner_radius=5, font=("Inknut Antiqua", 14))
cp_url.grid(row=0, column=0, padx=10, pady=(50, 30))

# Monstando os links
list_label = ctk.CTkScrollableFrame(app, width=462, height=142)
list_label.grid(row=1, column=0, padx=100, pady=10, sticky='ew', columnspan=3)
# Printa a lista de links
def printar_list():
    if cp_url.get() != '':
        adicionar_link()
        link_label = ctk.CTkLabel(list_label, text=cp_url.get(), font=("Inknut Antiqua", 12), fg_color="white", text_color="black")
        link_label.pack(pady=10)
        links_label.append(link_label) #copilot ()
        cp_url.delete(0, ctk.END)
    else:
        return

# Tipo da midia: Audio ou Video
midias = ["video", "audio"]
tipy_media = ctk.CTkComboBox(app, width=100, height=35, bg_color="#242424",values=midias, corner_radius=5, font=("Inknut Antiqua", 12))
tipy_media.grid(row=0, column=1, padx=(2, 12),  pady=(50, 30))

# Adiciona a lista o link
btn_add = ctk.CTkButton(app,text='ADICIONAR A FILA', width=126, height=35, fg_color="white", text_color="black", bg_color="#242424", corner_radius=20, font=("Inknut Antiqua", 12), command=printar_list)
btn_add.grid(row=0, column=2, padx=20, pady=(50, 30))

#Botão de baixar
btn_baixar = ctk.CTkButton(app,text='BAIXAR', width=97, height=35, text_color="black", fg_color="white", bg_color="#242424",font=("Inknut Antiqua", 12), corner_radius=5,command=baixar)
btn_baixar.grid(row=2, column=0, padx=350, pady=(20, 30), sticky='ew', columnspan=3)

app.mainloop()#Chama a janela