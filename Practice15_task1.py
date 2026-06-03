from tkinter import *
import requests
root = Tk()
def get_weather():
    city = cityField.get()

    key = 'bc31cf04fd37610dd64ffb2df2400bc7'
    url = 'http://api.openweathermap.org/data/2.5/weather'

    params = {'APPID': key, 'q': city, 'units': 'metric'}
    try:
        result = requests.get(url, params=params)
        weather = result.json()
        info['text'] = f'{str(weather["name"])}: {weather["main"]["temp"]} C'
    except Exception:
        info['text'] = "Ошибка получения данных..."

root['bg'] = '#fafafa'
root.title('Погодное приложение')
root.geometry('350x300')
root.resizable(width=False, height=False)
frame_top = Frame(root, bg='#e2bfff', bd=5)
frame_top.place(relx=0.15, rely=0.15, relwidth=0.7, relheight=0.25)
frame_bottom = Frame(root, bg='#e2bfff', bd=5)
frame_bottom.place(relx=0.15, rely=0.55, relwidth=0.7, relheight=0.1)
cityField = Entry(frame_top, bg='white', font=30)
cityField.pack()
btn = Button(frame_top, text=' Посмотреть погоду ', command=get_weather)
btn.pack()
info = Label(frame_bottom, text=' Погода в городе ', bg='#e2bfff', font=40)
info.pack()
root.mainloop()