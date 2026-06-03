from tkinter import *
import requests
root = Tk()
def get_city_info():
    city = cityField.get().strip()
    if not city:
        info['text'] = "Введите название города и увидите информацию о нем ^^"
        return
    try:
        url = 'https://ru.wikipedia.org/w/api.php'
        params = {
            'action': 'query',
            'format': 'json',
            'titles': city,
            'prop': 'extracts',
            'exintro': True,
            'explaintext': True,
            'redirects': 1
        }
        headers = {
            'User-Agent': 'CityInfoApp/1.0 (roze_alisa@mail.ru)'
        }
        result = requests.get(url, params=params, headers=headers, timeout=10)
        if result.status_code != 200:
            info['text'] = f"Ошибка сервера: {result.status_code}"
            return  
        data = result.json()
        pages = data['query']['pages']
        page_id = list(pages.keys())[0]
        if page_id == '-1':
            info['text'] = f"Статья '{city}' не найдена в Wikipedia"
            return
        page_data = pages[page_id]
        title = page_data.get('title', city)
        extract = page_data.get('extract', 'Информация отсутствует')
        sentences = extract.split('. ')
        short_text = '. '.join(sentences[:3])
        if not short_text.endswith('.'):
            short_text += '.'
        info['text'] = f"{title}\n\n{short_text}"
        
    except requests.exceptions.Timeout:
        info['text'] = "Превышено время ожидания...\nПроверьте интернет-соединение"
    except requests.exceptions.ConnectionError:
        info['text'] = "Ошибка подключения\nПроверьте интернет"
    except Exception as e:
        info['text'] = f"Ошибка: {str(e)[:80]}"

root['bg'] = '#fafafa'
root.title('Информация о городе (Wikipedia)')
root.geometry('800x700')  
root.resizable(width=False, height=False)
frame_top = Frame(root, bg='#d4edda', bd=5)
frame_top.place(relx=0.1, rely=0.05, relwidth=0.8, relheight=0.15)
frame_bottom = Frame(root, bg='#d4edda', bd=5)
frame_bottom.place(relx=0.1, rely=0.25, relwidth=0.8, relheight=0.65)  
cityField = Entry(frame_top, bg='white', font=30) 
cityField.pack(pady=10)
btn = Button(frame_top, text='Получить информацию', command=get_city_info)
btn.pack()
info = Label(frame_bottom, text='Введите название города и увидите информацию о нем ^^', bg='#d4edda', font=20, wraplength=300, justify=LEFT)
info.pack(expand=True, padx=10, pady=10)

root.mainloop()