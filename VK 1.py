import tkinter as tk
from PIL import Image, ImageTk
import os

def load_image(path, size=None):
    """Безопасная загрузка изображения с обработкой ошибок"""
    try:
        if not os.path.exists(path):
            print(f"Файл не найден: {path}")
            return None
            
        img = Image.open(path)
        if size:
            img = img.resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Ошибка загрузки изображения {path}: {e}")
        return None


def create_menu_button(parent, text, icon_img=None, active=False):
    """Создание элемента бокового меню с hover-эффектом"""
    frame = tk.Frame(parent, bg="white")
    frame.pack(fill="x", pady=2)

    bg_color = "#e7f3ff" if active else "white"
    btn_frame = tk.Frame(frame, bg=bg_color)
    btn_frame.pack(fill="x")

    if icon_img:
        icon_label = tk.Label(btn_frame, image=icon_img, bg=bg_color)
        icon_label.pack(side="left", padx=16, pady=12)
        icon_label.image = icon_img

    label = tk.Label(
        btn_frame,
        text=text,
        font=("Helvetica", 14),
        fg="#0078ff" if active else "#111111",
        bg=bg_color,
        anchor="w"
    )
    label.pack(side="left", pady=12)

    def on_enter(e):
        if not active:
            btn_frame.config(bg="#f0f7ff")

    def on_leave(e):
        if not active:
            btn_frame.config(bg="white")

    btn_frame.bind("<Enter>", on_enter)
    btn_frame.bind("<Leave>", on_leave)
    
    return btn_frame


def create_post_frame(parent, username, text, likes=0, comments=0):
    """Создание фрейма для поста"""
    post_frame = tk.Frame(parent, bg="white", bd=1, relief="solid", padx=16, pady=16)
    post_frame.pack(fill="x", pady=12, padx=0)
    
    # Заголовок поста с аватаром
    header_frame = tk.Frame(post_frame, bg="white")
    header_frame.pack(fill="x", pady=(0, 12))
    
    # Аватар пользователя
    avatar_img = load_image('icons/profile1.png', (40, 40))
    if avatar_img:
        avatar_label = tk.Label(header_frame, image=avatar_img, bg="white")
        avatar_label.pack(side="left", padx=(0, 12))
        avatar_label.image = avatar_img
    else:
        # Заглушка для аватара
        avatar_frame = tk.Frame(header_frame, bg="#0078ff", width=40, height=40)
        avatar_frame.pack(side="left", padx=(0, 12))
        avatar_frame.pack_propagate(False)
        tk.Label(avatar_frame, text=username[0], font=("Helvetica", 16, "bold"),
                 bg="#0078ff", fg="white").place(relx=0.5, rely=0.5, anchor="center")
    
    # Информация о пользователе
    user_frame = tk.Frame(header_frame, bg="white")
    user_frame.pack(side="left", fill="y")
    
    tk.Label(user_frame, text=username, font=("Helvetica", 14, "bold"),
             bg="white", fg="#111111").pack(anchor="w")
    tk.Label(user_frame, text="только что", font=("Helvetica", 11),
             bg="white", fg="#65676B").pack(anchor="w")
    
    # Текст поста
    tk.Label(post_frame, text=text, font=("Helvetica", 13),
             bg="white", fg="#111111", wraplength=600, justify="left").pack(anchor="w", pady=(0, 12))
    
    # Кнопки действий
    actions_frame = tk.Frame(post_frame, bg="white")
    actions_frame.pack(fill="x")
    
    # Кнопка "Нравится"
    like_frame = tk.Frame(actions_frame, bg="white")
    like_frame.pack(side="left", padx=(0, 20))
    
    like_btn = tk.Button(like_frame, text="👍", font=("Helvetica", 12),
                         bg="white", fg="#65676B", bd=0, relief="flat",
                         activebackground="#f0f2f5")
    like_btn.pack(side="left")
    
    tk.Label(like_frame, text=f" {likes}", font=("Helvetica", 12),
             bg="white", fg="#65676B").pack(side="left")
    
    # Кнопка "Комментировать"
    comment_frame = tk.Frame(actions_frame, bg="white")
    comment_frame.pack(side="left", padx=(0, 20))
    
    comment_btn = tk.Button(comment_frame, text="💬", font=("Helvetica", 12),
                            bg="white", fg="#65676B", bd=0, relief="flat",
                            activebackground="#f0f2f5")
    comment_btn.pack(side="left")
    
    tk.Label(comment_frame, text=f" {comments}", font=("Helvetica", 12),
             bg="white", fg="#65676B").pack(side="left")
    
    # Кнопка "Поделиться"
    share_btn = tk.Button(actions_frame, text="↪️ Поделиться", font=("Helvetica", 12),
                          bg="white", fg="#65676B", bd=0, relief="flat",
                          activebackground="#f0f2f5")
    share_btn.pack(side="left")
    
    return post_frame


def main():
    root = tk.Tk()
    root.title("ВКонтакте")
    root.geometry("1423x997")
    root.configure(bg="#f0f2f5")

    # Создаем папку для иконок, если её нет
    if not os.path.exists("icons"):
        os.makedirs("icons")
        print("Создана папка 'icons'. Добавьте туда ваши изображения:")
        print("- logo.png (356x62) - логотип ВКонтакте")
        print("- profile1.png - ваш аватар")
        print("- ad1.png, ad2.png - рекламные баннеры")
        print("- profile.png, feed.png, friends.png, chat.png - иконки меню")

    # Константы и пути
    LOGO_PATH = 'icons/logo.png'
    PROFILE_PHOTO_PATH = 'icons/profile1.png'

    AD_IMAGE_PATHS = [
        'icons/ad1.png',
        'icons/ad2.png',
    ]

    ICON_SIZE = (34, 34)

    # =====================================
    #   Подготовка иконок меню
    # =====================================
    menu_icons = {
        "Моя страница": "profile",
        "Новости": "feed",
        "Друзья": "friends",
        "Мессенджер": "chat",
    }

    icons = {}
    for text, icon_name in menu_icons.items():
        icon_path = f"icons/{icon_name}.png"
        icons[text] = load_image(icon_path, ICON_SIZE)
        if icons[text] is None:
            print(f"Не удалось загрузить иконку: {icon_path}")

    # =====================================
    #   ВЕРХНЯЯ ПАНЕЛЬ (Header)
    # =====================================
    header = tk.Frame(root, bg="white", height=60)
    header.pack(fill="x", side="top")
    header.pack_propagate(False)

    # Логотип ВКонтакте
    logo_frame = tk.Frame(header, bg="white")
    logo_frame.pack(side="left", padx=16, pady=10)

    logo_img = load_image(LOGO_PATH, (356, 62))
    if logo_img:
        tk.Label(logo_frame, image=logo_img, bg="white").pack(side="left")
        logo_frame.image = logo_img
    else:
        # Заглушка с логотипом ВК
        vk_frame = tk.Frame(logo_frame, bg="#0078ff", width=40, height=40)
        vk_frame.pack(side="left")
        vk_frame.pack_propagate(False)
        tk.Label(vk_frame, text="B", font=("Helvetica", 24, "bold"),
                 bg="#0078ff", fg="white").place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(logo_frame, text=" ВКонтакте", font=("Helvetica", 22, "bold"),
                 fg="#0078ff", bg="white").pack(side="left", padx=8)

    # Поле поиска
    search_frame = tk.Frame(header, bg="white")
    search_frame.pack(side="left", fill="x", expand=True, padx=40)

    search_entry = tk.Entry(
        search_frame,
        font=("Helvetica", 14),
        bg="#f0f2f5",
        relief="flat",
        bd=0,
        insertbackground="#0078ff"
    )
    search_entry.pack(fill="x", ipady=8, padx=20)
    search_entry.insert(0, "Поиск")
    
    def on_search_focus_in(event):
        if search_entry.get() == "Поиск":
            search_entry.delete(0, tk.END)
            search_entry.config(fg="#111111")
    
    def on_search_focus_out(event):
        if not search_entry.get():
            search_entry.insert(0, "Поиск")
            search_entry.config(fg="#888888")
    
    search_entry.bind("<FocusIn>", on_search_focus_in)
    search_entry.bind("<FocusOut>", on_search_focus_out)
    search_entry.config(fg="#888888")

    # Профиль пользователя
    profile_frame = tk.Frame(header, bg="white")
    profile_frame.pack(side="right", padx=16)

    tk.Label(
        profile_frame,
        text="Peryn",
        font=("Helvetica", 14, "bold"),
        bg="white"
    ).pack(side="left", padx=8)

    profile_img = load_image(PROFILE_PHOTO_PATH, (40, 40))
    if profile_img:
        tk.Label(profile_frame, image=profile_img, bg="white").pack(side="left")
        profile_frame.image = profile_img
    else:
        # Заглушка для аватара
        tk.Label(profile_frame, text="ВН", font=("Helvetica", 12, "bold"),
                 bg="#0078ff", fg="white", width=3, height=1).pack(side="left")

    # =====================================
    #   ОСНОВНОЙ КОНТЕЙНЕР
    # =====================================
    main_container = tk.Frame(root, bg="#f0f2f5")
    main_container.pack(fill="both", expand=True)

    # Левая панель навигации
    left_sidebar = tk.Frame(main_container, bg="white", width=240)
    left_sidebar.pack(side="left", fill="y")
    left_sidebar.pack_propagate(False)

    menu_items = ["Моя страница", "Новости", "Друзья", "Мессенджер"]

    for text in menu_items:
        create_menu_button(left_sidebar, text, icons.get(text), active=(text == "Новости"))

    # =====================================
    #   ЦЕНТРАЛЬНАЯ ЧАСТЬ — НОВОСТИ
    # =====================================
    feed_container = tk.Frame(main_container, bg="#f0f2f5")
    feed_container.pack(side="left", fill="both", expand=True, padx=20, pady=20)

    # Заголовок новостей
    feed_header = tk.Frame(feed_container, bg="#f0f2f5", height=60)
    feed_header.pack(fill="x", pady=(0, 20))
    feed_header.pack_propagate(False)

    tk.Label(
        feed_header,
        text="Новости",
        font=("Helvetica", 24, "bold"),
        bg="#f0f2f5",
        fg="#111111"
    ).pack(anchor="w", padx=10, pady=10)

    # Создаем Canvas и Scrollbar для новостей
    posts_canvas = tk.Canvas(feed_container, bg="#f0f2f5", highlightthickness=0)
    posts_scrollbar = tk.Scrollbar(feed_container, orient="vertical", command=posts_canvas.yview)
    
    posts_frame = tk.Frame(posts_canvas, bg="#f0f2f5")
    
    # Настройка прокрутки
    posts_frame.bind(
        "<Configure>",
        lambda e: posts_canvas.configure(scrollregion=posts_canvas.bbox("all"))
    )
    
    posts_canvas.create_window((0, 0), window=posts_frame, anchor="nw")
    posts_canvas.configure(yscrollcommand=posts_scrollbar.set)
    
    # Показываем canvas и scrollbar
    posts_canvas.pack(side="left", fill="both", expand=True)
    posts_scrollbar.pack(side="right", fill="y")

    # =====================================
    #   ДОБАВЛЯЕМ 2 ПОСТА
    # =====================================
    
    # Пост 1
    post1_frame = tk.Frame(posts_frame, bg="#f0f2f5")
    post1_frame.pack(fill="x", pady=(0, 20))
    
    create_post_frame(
        post1_frame,
        "Иван Епифанов",
        "Привет всем! Сегодня отличный день для изучения Python. Только что закончил работать над новым проектом - мессенджером на tkinter. Кто-нибудь еще увлекается разработкой на Python? 😊",
        likes=42,
        comments=7
    )
    
    # Пост 2
    post2_frame = tk.Frame(posts_frame, bg="#f0f2f5")
    post2_frame.pack(fill="x", pady=(0, 20))
    
    create_post_frame(
        post2_frame,
        "Мария Иванова",
        "Ребята, смотрите какая красота! Только что вернулась с похода в горы. Природа невероятная! Фотографии не передают всей красоты, но я старалась. Кто планирует отпуск на природу этим летом? 🌄",
        likes=89,
        comments=23
    )

    # =====================================
    #   ПРАВАЯ ПАНЕЛЬ — РЕКЛАМА И ДРУЗЬЯ
    # =====================================
    right_sidebar = tk.Frame(main_container, bg="white", width=320)
    right_sidebar.pack(side="right", fill="y")
    right_sidebar.pack_propagate(False)

    sidebar_container = tk.Frame(right_sidebar, bg="white")
    sidebar_container.pack(fill="both", expand=True, padx=0, pady=20)

    # Секция "Друзья онлайн"
    friends_frame = tk.Frame(sidebar_container, bg="white")
    friends_frame.pack(fill="x", padx=20, pady=(0, 20))
    
    tk.Label(friends_frame, text="Друзья онлайн", font=("Helvetica", 18, "bold"),
             bg="white", fg="#111111").pack(anchor="w", pady=(0, 15))
    
    online_friends = [
        ("Алексей Петров", "В сети"),
        ("Мария Иванова", "только что"),
        ("Дмитрий Сидоров", "В сети"),
        ("Ольга Смирнова", "был(а) 1 час назад"),
    ]
    
    for friend, status in online_friends:
        friend_frame = tk.Frame(friends_frame, bg="white")
        friend_frame.pack(fill="x", pady=8)
        
        # Аватар друга
        avatar_frame = tk.Frame(friend_frame, bg="#f0f2f5", width=36, height=36)
        avatar_frame.pack(side="left", padx=(0, 10))
        avatar_frame.pack_propagate(False)
        tk.Label(avatar_frame, text=friend[0], font=("Helvetica", 12, "bold"),
                 bg="#0078ff", fg="white").place(relx=0.5, rely=0.5, anchor="center")
        
        # Имя и статус
        info_frame = tk.Frame(friend_frame, bg="white")
        info_frame.pack(side="left", fill="y")
        
        tk.Label(info_frame, text=friend, font=("Helvetica", 13),
                 bg="white", fg="#111111").pack(anchor="w")
        
        status_color = "#4CAF50" if "В сети" in status else "#9E9E9E"
        tk.Label(info_frame, text=status, font=("Helvetica", 11),
                 bg="white", fg=status_color).pack(anchor="w")

    # Разделитель
    separator = tk.Frame(sidebar_container, bg="#f0f0f0", height=1)
    separator.pack(fill="x", padx=20, pady=10)

    # Секция "Рекомендуем"
    tk.Label(sidebar_container, text="Рекомендуем", font=("Helvetica", 18, "bold"),
             bg="white", fg="#111111").pack(pady=(0, 15), padx=20, anchor="w")

    # Показываем рекламу или заглушки
    ads_to_show = min(2, len(AD_IMAGE_PATHS))

    if ads_to_show == 0:
        # Заглушки для рекламы
        ad_texts = ["Специальное предложение", "Популярные группы"]
        for i in range(2):
            ad_frame = tk.Frame(sidebar_container, bg="#f0f2f5", height=120, 
                               relief="solid", bd=1)
            ad_frame.pack(fill="x", padx=20, pady=(0, 20))
            ad_frame.pack_propagate(False)
            
            tk.Label(ad_frame, text=ad_texts[i], font=("Helvetica", 14, "bold"),
                    bg="#f0f2f5", fg="#0078ff").place(relx=0.5, rely=0.4, anchor="center")
            tk.Label(ad_frame, text="Рекламный блок", font=("Helvetica", 11),
                    bg="#f0f2f5", fg="#65676B").place(relx=0.5, rely=0.6, anchor="center")
    else:
        for i in range(ads_to_show):
            ad_path = AD_IMAGE_PATHS[i]
            ad_frame = tk.Frame(sidebar_container, bg="white", relief="solid", bd=1)
            ad_frame.pack(fill="x", padx=20, pady=(0, 20))
            
            ad_img = load_image(ad_path, (280, 140))
            if ad_img:
                label = tk.Label(ad_frame, image=ad_img, bg="white")
                label.pack(pady=10, anchor="center")
                label.image = ad_img
            else:
                # Заглушка для рекламы
                tk.Label(ad_frame, text="Реклама", font=("Helvetica", 14, "bold"),
                        bg="#f0f2f5", fg="#0078ff", height=6, width=25).pack(pady=20)

    # Кнопка "Написать пост"
    new_post_btn = tk.Button(sidebar_container, text="✏️ Написать пост", 
                            font=("Helvetica", 13, "bold"),
                            bg="#0078ff", fg="white",
                            relief="flat", bd=0,
                            height=2, width=20)
    new_post_btn.pack(pady=20, padx=20, fill="x")

    root.mainloop()


if __name__ == "__main__":
    main()