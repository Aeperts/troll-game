import random
from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.animation import Animation  # Подключаем инструмент для плавного движения

class TrollGame(App):
    def build(self):
        # Создаем счетчик, сколько раз игрок пытался нажать (переменная)
        self.popytki = 0

        # Создаем «сцену» (экран), где можно ставить предметы по координатам
        ekran = FloatLayout()

        # 1. Надпись с заданием сверху
        self.nadpis = Label(
            text="Нажми «Выйти», если сможешь!",
            font_size="22sp",
            pos_hint={"center_x": 0.5, "center_y": 0.85}
        )

        # 2. Надпись со счетчиком попыток
        self.schetchik = Label(
            text="Попыток поймать: 0",
            font_size="18sp",
            color=(0.7, 0.7, 0.7, 1),  # Серый цвет текста
            pos_hint={"center_x": 0.5, "center_y": 0.78}
        )

        # 3. Сама кнопка «Выйти»
        self.knopka = Button(
            text="Выйти",
            size_hint=(0.35, 0.12),  # Ширина 35% экрана, высота 12%
            pos_hint={"center_x": 0.5, "center_y": 0.5},  # Ровно в центре
            background_color=(1, 0.2, 0.2, 1),  # Красный цвет (R, G, B, Прозрачность)
            font_size="20sp",
            bold=True  # Жирный шрифт
        )

        # Привязываем нажатие (как в Scratch: «когда спрайт нажат»)
        self.knopka.bind(on_press=self.ubegay)

        # Добавляем все созданные элементы на экран
        ekran.add_widget(self.nadpis)
        ekran.add_widget(self.schetchik)
        ekran.add_widget(self.knopka)

        return ekran

    def ubegay(self, instance):
        # Увеличиваем счетчик попыток на 1
        self.popytki += 1
        self.schetchik.text = f"Попыток поймать: {self.popytki}"

        # Выбираем новые случайные координаты (от 15% до 85% экрана, чтобы не ушла за край)
        noviy_x = random.uniform(0.15, 0.85)
        noviy_y = random.uniform(0.15, 0.70)

        # Делаем кнопку чуть меньше при каждом нажатии (но не меньше 15% ширины)
        novaya_shirina = max(0.15, self.knopka.size_hint[0] - 0.015)
        novaya_vysota = max(0.06, self.knopka.size_hint[1] - 0.005)

        # В Scratch это блок «плыть 0.15 секунд в точку x, y»
        anim = Animation(
            pos_hint={"center_x": noviy_x, "center_y": noviy_y},
            size_hint=(novaya_shirina, novaya_vysota),
            duration=0.15
        )
        anim.start(self.knopka)

        # Меняем цвет кнопки на случайный яркий
        self.knopka.background_color = (
            random.uniform(0.3, 1.0),  # Красный
            random.uniform(0.3, 1.0),  # Зеленый
            random.uniform(0.3, 1.0),  # Синий
            1                          # Непрозрачность
        )

        # Список дразнилок
        frazy = ["Мимо!", "Не поймаешь!", "Ой, убежала!", "Почти!", "Я тут!", "Слабо?"]
        self.knopka.text = random.choice(frazy)

        # Особая реакция, если игрок пытается уже 10 раз
        if self.popytki == 10:
            self.nadpis.text = "Ты очень упорный! Но выхода нет :)"
        elif self.popytki == 20:
            self.nadpis.text = "Ладно, я устала... Шучу, лови дальше!"

TrollGame().run()
