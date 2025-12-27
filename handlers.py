from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import Command
import logging

from config import EMDR_COURSE_URL

router = Router()
bot = None  # Глобальная переменная для бота

def set_bot(bot_instance):
    """Установка глобального бота"""
    global bot
    bot = bot_instance

class SalesFunnel(StatesGroup):
    waiting_for_profession = State()
    waiting_for_resistant_cases = State()
    waiting_for_faster_results = State()
    waiting_for_who_recommendation = State()
    final_offer = State()

class ApplicationForm(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_email = State()
    waiting_for_time = State()
    confirm_application = State()

def create_main_menu_button():
    """Создает кнопку главного меню"""
    return [InlineKeyboardButton(text="🏠 Главное меню", callback_data="main_menu")]

def create_application_button():
    """Создает кнопку подачи заявки"""
    return [InlineKeyboardButton(text="📝 Оставить заявку", callback_data="start_application")]

@router.callback_query(F.data == "main_menu")
async def handle_main_menu(callback: CallbackQuery, state: FSMContext):
    """Обработчик кнопки главного меню"""
    await callback.answer()

    await state.clear()

    welcome_text = """
👋 Привет! Я бот-помощник для практикующих психологов.

К вам приходят клиенты приходят с тяжелыми травмами, ПТСР, тревогой и депрессией. Вы работаете месяцами, но результаты скромные. Клиенты уходят разочарованными.

А что если есть метод, который позволяет достичь глубоких изменений за 6-12 сессий вместо 16-20? Метод, рекомендованный ВОЗ как терапия первой линии для ПТСР?

Этот метод - EMDR-терапия. Она не только ускоряет выздоровление, но и позволяет вам увеличить доход в разы, привлекая клиентов, готовых платить за быстрые и глубокие изменения.

Давайте проверим, подходит ли это вам.

Вы практикующий психолог?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, я психолог", callback_data="psychologist_yes")],
        [InlineKeyboardButton(text="Нет, но интересно", callback_data="psychologist_no")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(welcome_text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.waiting_for_profession)

@router.callback_query(F.data == "start_application")
async def handle_start_application(callback: CallbackQuery, state: FSMContext):
    """Обработчик начала формы заявки"""
    await callback.answer()

    await state.clear()

    name_text = """
📝 Заявки на курс EMDR-терапии

Для связи с вами нам нужно знать ваши контактные данные.

Шаг 1 из 4: Ваше имя

Как вас зовут? (Имя и Отчество)
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        create_main_menu_button()
    ])

    await callback.message.edit_text(name_text, reply_markup=keyboard)
    await state.set_state(ApplicationForm.waiting_for_name)

@router.message(ApplicationForm.waiting_for_name)
async def handle_application_name(message: Message, state: FSMContext):
    """Обработка имени в форме заявки"""
    name = message.text.strip()

    if len(name) < 2:
        await message.answer("❌ Пожалуйста, введите корректное имя (минимум 2 символа)")
        return

    await state.update_data(name=name)

    phone_text = f"""
✅ Спасибо, {name}!

Шаг 2 из 4: Контактный телефон

Укажите ваш номер телефона для связи:
(Пример: +7 999 123-45-67)
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        create_main_menu_button()
    ])

    await message.answer(phone_text, reply_markup=keyboard)
    await state.set_state(ApplicationForm.waiting_for_phone)

@router.message(ApplicationForm.waiting_for_phone)
async def handle_application_phone(message: Message, state: FSMContext):
    """Обработка телефона в форме заявки"""
    phone = message.text.strip()

    # Простая проверка телефона
    if len(phone) < 10 or not any(char.isdigit() for char in phone):
        await message.answer("❌ Пожалуйста, введите корректный номер телефона")
        return

    await state.update_data(phone=phone)

    email_text = """
✅ Отлично!

Шаг 3 из 4: Email (опционально)

Укажите ваш email адрес (не обязательно, но желательно):
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⏭️ Пропустить", callback_data="skip_email")],
        create_main_menu_button()
    ])

    await message.answer(email_text, reply_markup=keyboard)
    await state.set_state(ApplicationForm.waiting_for_email)

@router.callback_query(F.data == "skip_email", ApplicationForm.waiting_for_email)
async def handle_skip_email(callback: CallbackQuery, state: FSMContext):
    """Пропуск email"""
    await callback.answer()
    await state.update_data(email="Не указан")

    time_text = """
✅ Понятно!

Шаг 4 из 4: Удобное время для связи

Когда вам удобно поговорить с нашим менеджером?

Выберите удобное время по МСК или напишите свое:
• Утро (9:00-12:00)
• День (12:00-17:00)
• Вечер (17:00-21:00)
• Выходные ()
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌅 Утро", callback_data="time_morning")],
        [InlineKeyboardButton(text="🌞 День", callback_data="time_day")],
        [InlineKeyboardButton(text="🌆 Вечер", callback_data="time_evening")],
        [InlineKeyboardButton(text="🏖️ Выходные", callback_data="time_weekend")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(time_text, reply_markup=keyboard)
    await state.set_state(ApplicationForm.waiting_for_time)

@router.message(ApplicationForm.waiting_for_email)
async def handle_application_email(message: Message, state: FSMContext):
    """Обработка email в форме заявки"""
    email = message.text.strip()

    # Простая проверка email
    if "@" not in email or "." not in email:
        await message.answer("❌ Пожалуйста, введите корректный email адрес или нажмите 'Пропустить'")
        return

    await state.update_data(email=email)

    time_text = """
✅ Спасибо!

Шаг 4 из 4: Удобное время для связи

Когда вам удобно поговорить с нашим менеджером?

Выберите удобное время или напишите свое:
• Утро (9:00-12:00)
• День (12:00-17:00)
• Вечер (17:00-21:00)
• Выходные
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌅 Утро", callback_data="time_morning")],
        [InlineKeyboardButton(text="🌞 День", callback_data="time_day")],
        [InlineKeyboardButton(text="🌆 Вечер", callback_data="time_evening")],
        [InlineKeyboardButton(text="🏖️ Выходные", callback_data="time_weekend")],
        create_main_menu_button()
    ])

    await message.answer(time_text, reply_markup=keyboard)
    await state.set_state(ApplicationForm.waiting_for_time)

@router.callback_query(F.data.in_(["time_morning", "time_day", "time_evening", "time_weekend"]), ApplicationForm.waiting_for_time)
async def handle_time_selection(callback: CallbackQuery, state: FSMContext):
    """Обработка выбора времени"""
    await callback.answer()

    time_options = {
        "time_morning": "Утро (9:00-12:00)",
        "time_day": "День (12:00-17:00)",
        "time_evening": "Вечер (17:00-21:00)",
        "time_weekend": "Выходные"
    }

    selected_time = time_options[callback.data]
    await state.update_data(time=selected_time)

    # Получаем все данные
    data = await state.get_data()
    name = data.get('name')
    phone = data.get('phone')
    email = data.get('email', 'Не указан')
    time = data.get('time')

    # Сохраняем заявку
    await save_application(bot, name, phone, email, time)

    # Отправляем уведомление администратору
    await notify_admin(bot, name, phone, email, time)

    confirm_text = f"""
🎉 Заявка успешно отправлена!

**Ваши данные:**
👤 Имя: {name}
📱 Телефон: {phone}
📧 Email: {email}
⏰ Время связи: {time}

Наш менеджер свяжется с вами в ближайшее время!

📞 Для получения дополнительной информации: +7 999 894-38-67
💬 Telegram: @TatianaThuret
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎓 Перейти на сайт", url=EMDR_COURSE_URL)],
        create_main_menu_button()
    ])

    await callback.message.edit_text(confirm_text, reply_markup=keyboard)
    await state.clear()

@router.message(ApplicationForm.waiting_for_time)
async def handle_custom_time(message: Message, state: FSMContext):
    """Обработка пользовательского времени"""
    custom_time = message.text.strip()

    if len(custom_time) < 3:
        await message.answer("❌ Пожалуйста, укажите более подробное время для связи")
        return

    await state.update_data(time=custom_time)

    # Получаем все данные
    data = await state.get_data()
    name = data.get('name')
    phone = data.get('phone')
    email = data.get('email', 'Не указан')
    time = data.get('time')

    # Сохраняем заявку
    await save_application(bot, name, phone, email, time)

    # Отправляем уведомление администратору
    await notify_admin(bot, name, phone, email, time)

    confirm_text = f"""
🎉 **Заявка успешно отправлена!**

**Ваши данные:**
👤 Имя: {name}
📱 Телефон: {phone}
📧 Email: {email}
⏰ Время связи: {time}

Наш менеджер свяжется с вами в ближайшее время!

📞 Для дополнительной информации: +7 999 894-38-67
💬 Telegram: @TatianaThuret
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎓 Перейти на сайт", url=EMDR_COURSE_URL)],
        create_main_menu_button()
    ])

    await message.answer(confirm_text, reply_markup=keyboard)
    await state.clear()

async def save_application(bot, name: str, phone: str, email: str, time: str):
    """Сохранение заявки в базу данных и файл"""
    try:
        import datetime
        import json
        import os

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        date_only = datetime.datetime.now().strftime("%Y-%m-%d")

        # Создаем запись заявки
        application = {
            "timestamp": timestamp,
            "date": date_only,
            "name": name,
            "phone": phone,
            "email": email,
            "preferred_time": time,
            "status": "new"
        }

        # Сохраняем в JSON базу данных
        db_file = "applications_db.json"
        if os.path.exists(db_file):
            with open(db_file, "r", encoding="utf-8") as f:
                try:
                    applications = json.load(f)
                except:
                    applications = []
        else:
            applications = []

        applications.append(application)

        with open(db_file, "w", encoding="utf-8") as f:
            json.dump(applications, f, ensure_ascii=False, indent=2)

        # Также сохраняем в текстовый файл для удобства чтения
        with open("applications.txt", "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] НОВАЯ ЗАЯВКА\n")
            f.write(f"Имя: {name}\n")
            f.write(f"Телефон: {phone}\n")
            f.write(f"Email: {email}\n")
            f.write(f"Время связи: {time}\n")
            f.write("-" * 50 + "\n")

        print(f"✅ Заявка сохранена в базу: {name} - {phone}")

    except Exception as e:
        print(f"❌ Ошибка сохранения заявки: {e}")

async def notify_admin(bot, name: str, phone: str, email: str, time: str):
    """Отправка уведомления администратору в Telegram"""
    try:
        from config import ADMIN_CHAT_ID
        if ADMIN_CHAT_ID:
            admin_message = f"""
🔔 **НОВАЯ ЗАЯВКА НА КУРС EMDR**

👤 Имя: {name}
📱 Телефон: {phone}
📧 Email: {email}
⏰ Время связи: {time}

❗️ Необходимо связаться с клиентом в ближайшее время!
"""

            await bot.send_message(chat_id=ADMIN_CHAT_ID, text=admin_message)
            print(f"✅ Уведомление отправлено администратору: {name}")
        else:
            print("⚠️ ADMIN_CHAT_ID не настроен")
    except Exception as e:
        print(f"❌ Ошибка отправки уведомления администратору: {e}")

@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    """Начало воронки продаж"""
    await state.clear()

    welcome_text = """
👋 Привет! Я бот-помощник для практикующих психологов.

К вам приходят клиенты приходят с тяжелыми травмами, ПТСР, тревогой и депрессией. Вы работаете месяцами, но результаты скромные. Клиенты уходят разочарованными.

А что если есть метод, который позволяет достичь глубоких изменений за 6-12 сессий вместо 16-20? Метод, рекомендованный ВОЗ как терапия первой линии для ПТСР?

Этот метод - EMDR-терапия. Она не только ускоряет выздоровление, но и позволяет вам увеличить доход в разы, привлекая клиентов, готовых платить за быстрые и глубокие изменения.

Давайте проверим, подходит ли это вам.

Вы практикующий психолог?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, я психолог", callback_data="psychologist_yes")],
        [InlineKeyboardButton(text="Нет, но интересно", callback_data="psychologist_no")],
        create_main_menu_button()
    ])

    await message.answer(welcome_text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.waiting_for_profession)

@router.callback_query(F.data == "psychologist_yes")
async def handle_psychologist_yes(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    question_text = """
Отлично! Как практикующий психолог, вы наверняка сталкиваетесь с резистентными случаями - когда клиенты не реагируют на стандартную терапию, или прогресс идет очень медленно.

Сталкиваетесь ли вы с такими случаями в своей практике?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, постоянно", callback_data="resistant_yes")],
        [InlineKeyboardButton(text="Иногда", callback_data="resistant_sometimes")],
        [InlineKeyboardButton(text="Редко", callback_data="resistant_no")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(question_text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.waiting_for_resistant_cases)

@router.callback_query(F.data == "psychologist_no")
async def handle_psychologist_no(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    text = """
Понятно. Но если вы интересуетесь психологией или планируете начать практику, EMDR-терапия - отличный инструмент для быстрого старта и высокой эффективности.

Хотите узнать больше о методе, который рекомендует ВОЗ?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, расскажи", callback_data="interested_yes")],
        [InlineKeyboardButton(text="Нет, спасибо", callback_data="interested_no")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.final_offer)

@router.callback_query(F.data.in_(["resistant_yes", "resistant_sometimes"]))
async def handle_resistant_cases(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    question_text = """
Понимаю. В таких ситуациях хочется помогать клиентам эффективнее.

Хотели бы вы овладеть методом, который позволяет достигать значимых результатов за 6-12 сессий вместо месяцев работы? Методом, который работает на физиологическом уровне и перестраивает травматические воспоминания?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, очень хочу!", callback_data="faster_results_yes")],
        [InlineKeyboardButton(text="Интересно, но сомневаюсь", callback_data="faster_results_maybe")]
    ])

    await callback.message.edit_text(question_text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.waiting_for_faster_results)

@router.callback_query(F.data == "resistant_no")
async def handle_no_resistant_cases(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    text = """
Замечательно, что у вас такие успешные результаты! Но даже в успешной практике есть пространство для роста.

EMDR-терапия поможет вам еще больше усилить вашу практику и привлекать клиентов, ищущих глубокие изменения.

Заинтересованы?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, хочу узнать", callback_data="interested_yes")],
        [InlineKeyboardButton(text="Пока нет", callback_data="interested_no")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.final_offer)

@router.callback_query(F.data == "faster_results_yes")
async def handle_faster_results_yes(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    question_text = """
Отлично! Вы на правильном пути.

А знали ли вы, что EMDR-терапия рекомендована Всемирной организацией здравоохранения (ВОЗ) и Министерством здравоохранения России как терапия первой линии для лечения ПТСР?

Метод прошел более 120 научных исследований и доказал свою эффективность.

Готовы ли вы освоить этот мощный инструмент и увеличить свой доход?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, готов!", callback_data="who_ready_yes")],
        [InlineKeyboardButton(text="Расскажи подробнее", callback_data="who_details")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(question_text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.waiting_for_who_recommendation)

@router.callback_query(F.data == "faster_results_maybe")
async def handle_faster_results_maybe(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    text = """
Понимаю вашу осторожность. Давайте я расскажу о преимуществах метода:

✅ Доказанная эффективность в 120+ исследованиях
✅ Рекомендация ВОЗ для лечения ПТСР
✅ Результаты за 6-12 сессий вместо месяцев
✅ Физиологический подход к переработке травм
✅ Увеличение дохода 

Теперь вы готовы узнать больше?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да, теперь интересно", callback_data="who_ready_yes")],
        [InlineKeyboardButton(text="Все равно сомневаюсь", callback_data="interested_no")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.final_offer)

@router.callback_query(F.data.in_(["who_ready_yes", "who_details"]))
async def handle_who_ready(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    final_offer_text = f"""
🎯 Превосходно! Вы готовы к следующему шагу.

EMDR-терапия (1 и 2 ступень) + модификации ДПДГ - это ваш путь к:

🚀 Быстрым результатам - 6-12 сессий вместо месяцев
💰 Увеличению дохода 
🏆 Международным стандартам - обучение по Institute EMDR-IMO France
📚 Комплексному подходу - классический EMDR + российские модификации

Старт обучения: 28 января 2026
Формат: Живые онлайн-уроки (среда и пятница, 15:00-17:00 МСК)
Длительность: 4.5 месяца
Документы: Удостоверение государсвенного образца о повышении квалификации, который дает право на ведение деятельности и трудоустройство
Свидетельство государственного образца о прохождении 20 супервизий


💡 Специальное предложение:
Оплатите до 01.01.2026 и получите скидку 10%!

Цена со скидкой: 63 000 ₽ (вместо 70 000 ₽)

Готовы записаться на курс?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎓 Записаться на курс", url=EMDR_COURSE_URL)],
        [InlineKeyboardButton(text="📝 Оставить заявку", callback_data="start_application")],
        [InlineKeyboardButton(text="📞 Консультация", callback_data="consultation")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(final_offer_text, reply_markup=keyboard)
    await state.set_state(SalesFunnel.final_offer)

@router.callback_query(F.data.in_(["interested_yes", "interested_no"]))
async def handle_interested_response(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    if callback.data == "interested_no":
        goodbye_text = """
Понимаю. Если измените решение, всегда можете вернуться командой /start

Успехов в вашей практике! 👋
"""
        await callback.message.edit_text(goodbye_text)
        await state.clear()
        return

    # interested_yes - показать предложение
    offer_text = f"""
Отлично! EMDR-терапия - это научно обоснованный метод, который поможет вам начать успешную практику или усилить существующую.

**Что вы получите:**
✅ Краткосрочную терапию с доказанной эффективностью
✅ Инструменты для работы с травмами, ПТСР, тревогой
✅ Международные стандарты обучения
✅ Увеличение дохода за счет привлечения платящих клиентов

**Подробности курса:**
• Старт: 28 января 2026
• Формат: онлайн-уроки
• Длительность: 4.5 месяца
• Цена: от 63 000 ₽ со скидкой

Хотите узнать больше и записаться?
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎓 Узнать подробнее", url=EMDR_COURSE_URL)],
        [InlineKeyboardButton(text="📝 Оставить заявку", callback_data="start_application")],
        [InlineKeyboardButton(text="📞 Консультация", callback_data="consultation")],
        create_main_menu_button()
    ])

    await callback.message.edit_text(offer_text, reply_markup=keyboard)

@router.callback_query(F.data == "consultation")
async def handle_consultation(callback: CallbackQuery):
    await callback.answer()

    consultation_text = """
📞 **Консультация по курсу**

Наши менеджеры:
• Ответят на все вопросы о курсе
• Рассказжут о формате оплаты (30/40/30)
• Помогут с записью

Напишите нам: @TatianaThuret или позвоните: +7 999 894-38-67

Или перейдите на сайт для записи:
"""

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌐 Перейти на сайт", url=EMDR_COURSE_URL)],
        create_main_menu_button()
    ])

    await callback.message.edit_text(consultation_text, reply_markup=keyboard)

@router.message()
async def handle_unknown_message(message: Message):
    """Обработка неизвестных сообщений"""
    text = """
Я - бот для знакомства с EMDR-терапией. 

Используйте /start чтобы начать разговор о том, как улучшить вашу практику и увеличить доход.

Если есть вопросы, напишите нам: @instsocium
"""
    await message.answer(text)
