"""The pages of «Партейка»: support and privacy policy. `build.py` draws them with the rest of the site.

The app speaks only Russian, so here the Russian page is the main one: it lives at <page>/ and the App Store
links point to it. The English translation lives at <page>/en/ and says that the Russian version applies.

What the policy says is checked against the app's code (game repo, `AppStore/Site/README.md`). When the app
starts to keep, send or ask for anything new, change both languages and `UPDATED` before that version is released.
Names of buttons must match the app, letter for letter.
"""

LANGS = [("ru", "Русский"), ("en", "English")]
MAIN = "ru"
PRIVACY, SUPPORT = "parteyka/privacy-policy/", "parteyka/support/"

# The day the current policy was published.
UPDATED = {"ru": "2 января 2027 г.", "en": "January 2, 2027"}

NAME = {"ru": "Партейка", "en": "Партейка (Parteyka)"}
TRANSLATION_NOTE = {"en": "This is a translation. If it differs from the {main}, the Russian version applies."}
MAIN_VERSION = {"en": "Russian version"}

PRIVACY_TEXT = {
    "ru": dict(
        effective="Дата вступления в силу",
        intro="«Партейка» (далее — «приложение») — сборник нард, пасьянсов и карточных игр для iPhone. Его "
              "разработчик работает под именем exception games: это человек или компания, указанные на странице "
              "приложения в App Store в строке «Провайдер» (продавец). Он отвечает за эту политику (далее — «мы»). "
              "Здесь написано, что происходит с "
              "информацией в приложении, на этом сайте и в письмах в поддержку.",
        summary="Коротко: приложение не собирает никаких данных. Ваши партии и настройки остаются на вашем телефоне. "
                "Добровольные платежи автору проводит Apple, и мы никогда не видим платёжных данных.",
        sections=[
            ("Какие данные собирает приложение", [
                "Никаких. Приложение не собирает, не передаёт, не продаёт и не раскрывает персональные данные. В нём "
                "нет "
                "рекламы, аналитики, регистрации, отслеживания и стороннего кода, и оно ничего не отправляет нам.",
                "Все игры работают без интернета. Приложение обращается только к App Store от Apple и только ради "
                "добровольных платежей (см. «Поддержать автора»). Там, где этого требует закон, оно может узнать у "
                "iOS возрастную группу (см. «Проверка возраста»).",
            ]),
            ("Что хранится на телефоне", [
                "Чтобы игра открывалась там, где вы её закрыли, приложение хранит на вашем телефоне:",
                ["партии: карты, шашки, кости, сделанные ходы и счёт. Если сохранённую партию не удалось прочитать, "
                 "приложение откладывает её копию там же, на телефоне;",
                 "какие игры начаты и какая была открыта последней;",
                 "выбранный вид стола и шашек и отметку о том, что вы получили сюрприз за поддержку автора."],
                "Имени и других сведений о вас приложение не спрашивает; единственное исключение описано в разделе "
                "«Проверка возраста», и ответ не хранится. Всё перечисленное никуда не отправляется. Оно может попасть в резервную копию телефона, если вы её делаете: в iCloud или на "
                "компьютере, на условиях Apple.",
            ]),
            ("Поддержать автора", [
                "Все игры бесплатные. Кто хочет, может поддержать автора: это добровольная разовая покупка, одна из "
                "нескольких сумм на выбор. Суммы видны только после примера на умножение, чтобы туда не попали дети. В "
                "благодарность вы получите новый вид шашек, на игру он не влияет.",
                "Каждый платёж проводит Apple через свою систему StoreKit, по собственным условиям и политике "
                "конфиденциальности. Мы никогда не видим вашего имени, Аккаунта Apple, платёжных данных и адреса. "
                "Apple "
                "передаёт нам только отчёты о продажах, по которым нельзя понять, кто платил.",
                "Через StoreKit приложение обращается к App Store в двух случаях: когда вы открываете суммы, платите "
                "или возвращаете сюрприз и когда приложение запускается, чтобы узнать, были ли с вашего Аккаунта "
                "Apple такие платежи и не завершился ли новый. На телефоне остаётся только отметка о сюрпризе, "
                "сведений о платежах приложение не хранит.",
            ]),
            ("Проверка возраста", [
                "В некоторых местах, например в отдельных штатах США, закон требует, чтобы приложения узнавали возраст "
                "тех, кто ими пользуется. Там на iPhone с iOS 26.2 или новее «Партейка» при запуске спрашивает у "
                "системы, исполнилось ли 18 лет владельцу Аккаунта Apple на этом устройстве. iOS сообщает возрастную группу, а ещё может "
                "сообщить, как она подтверждена и включён ли родительский контроль. Дату рождения она не сообщает. iOS "
                "может сначала спросить вашего согласия или показать уведомление.",
                "Игры одинаковы для любого возраста, поэтому ответ ни на что не влияет. Приложение сразу его забывает: "
                "не сохраняет, не кладёт в резервную копию и никому не отправляет. В остальных местах оно о возрасте не "
                "спрашивает.",
            ]),
            ("Чем приложение не пользуется", [
                "Приложение не использует геолокацию, камеру, микрофон, фото, контакты, датчики движения и "
                "уведомления и "
                "не просит к ним доступа.",
            ]),
            ("Третьи стороны", [
                "В приложении нет стороннего кода, а у нас нет никаких серверов. Кроме обращений к App Store ради "
                "добровольных платежей, приложение ничего никому не отправляет. Загрузки, обновления, резервные "
                "копии телефона, добровольные платежи и сведения о возрастной группе обрабатывает "
                "Apple в соответствии с собственной политикой конфиденциальности.",
                "Если в настройках iOS вы разрешили делиться аналитикой с разработчиками, Apple может передавать нам "
                "анонимные отчёты о сбоях и обобщённую статистику, по которым нельзя понять, о ком они.",
            ]),
            ("Хранение и удаление данных", [
                "Данные остаются на телефоне, пока вы их не удалите. Новая партия заменяет прежнюю партию той же игры. "
                "Удаление приложения стирает с телефона все партии, отложенные копии и настройки. То, что попало в "
                "резервную копию телефона, исчезнет вместе с этой копией. Сведения о самих платежах хранит Apple в "
                "истории покупок вашего Аккаунта Apple.",
                "Приложение никогда не отправляет нам ваши данные, поэтому из приложения на нашей стороне нечего "
                "хранить, "
                "искать или удалять.",
            ]),
            ("Письма в поддержку", [
                "Если вы нам напишете, мы получим ваш адрес электронной почты и всё, что вы напишете в письме или "
                "приложите к нему (например, снимок экрана). Мы используем эти данные только для ответа и удаляем "
                "переписку в течение 12 месяцев после решения вопроса или раньше по вашей просьбе. Почту доставляет "
                "и хранит iCloud Mail от Apple, больше мы никому её не передаём.",
            ]),
            ("Этот сайт", [
                "Этот сайт не использует файлы cookie и аналитику. Он размещён на GitHub Pages, который может "
                "записывать "
                "IP-адреса посетителей в целях безопасности согласно положению GitHub о "
                "конфиденциальности. В приложении на него ведут две ссылки на экране «О приложении», их открывает "
                "браузер телефона.",
            ]),
            ("Дети", [
                "Приложение не рассчитано специально на детей, но сыграть может и ребёнок. Оно не собирает сведений "
                "ни о "
                "ком, включая детей младше 13 лет. В нём нет рекламы, регистрации, чата и ссылок на соцсети. Всё, что "
                "связано с деньгами, закрыто примером на умножение. Просим, чтобы в поддержку писал взрослый.",
            ]),
            ("Ваши права", [
                "Законы о защите персональных данных, например Общий регламент ЕС по защите данных (GDPR), дают вам "
                "право узнать, какие ваши персональные данные у нас есть, и потребовать их исправления или удаления. "
                "Приложение не передаёт нам никаких данных; единственное, что у нас может быть, — ваши письма в "
                "поддержку. Чтобы спросить о них или попросить их удалить, напишите на {mail}. Вы также можете подать "
                "жалобу в орган по защите персональных данных в вашей стране.",
            ]),
            ("Изменения", [
                "Если будущая версия изменит обработку данных, эта страница будет обновлена до выхода такой версии, а "
                "дата вступления в силу вверху изменится.",
            ]),
            ("Контакты", ["exception games · {mail}"]),
        ]),
    "en": dict(
        effective="Effective date",
        intro="«Партейка» (Parteyka, “the app”) is a collection of backgammon games, solitaires and card games for "
              "iPhone, "
              "in Russian. Its developer works under the name exception games: the person or company shown as the "
              "Seller (in some countries, the Provider) on the app’s App Store page, who is responsible for this "
              "policy (“we”). "
              "This policy explains what happens to information in the app, on this website and in messages to "
              "support.",
        summary="In short: the app collects no data. Your games and settings stay on your phone. Apple handles the "
                "voluntary "
                "payments to the author, and we never see payment details.",
        sections=[
            ("Data the app collects", [
                "None. The app does not collect, transmit, sell or share any personal data. It contains no "
                "advertising, "
                "analytics, accounts, tracking or third-party code, and it never sends anything to us.",
                "All games work without the internet. The app contacts only Apple’s App Store, and only for the "
                "voluntary payments (see “Supporting the author”). Where a law requires it, it may also learn the age "
                "group from iOS (see “Age check”).",
            ]),
            ("Data stored on your phone", [
                "To open a game where you closed it, the app keeps on your phone:",
                ["your games: cards, checkers, dice, the moves made and the score. If a saved game cannot be read, "
                 "the app "
                 "sets a copy of it aside, also on the phone;",
                 "which games have been started and which one was open last;",
                 "the look you picked for the table and the checkers, and a note that you received the surprise for "
                 "supporting the author."],
                "The app does not ask for your name or anything else about you; the only exception is described under "
                "“Age check”, and that answer is not kept. The app never sends any of the above anywhere. "
                "It may be included in a backup of your phone, if you make one, in iCloud or on a computer, under "
                "Apple’s "
                "terms.",
            ]),
            ("Supporting the author", [
                "All games are free. Whoever wants to can support the author with a voluntary one-time purchase, one "
                "of "
                "several amounts. The amounts are shown only after a multiplication, to keep children out. As a "
                "thank-you "
                "you get a new kind of checkers, which does not affect play.",
                "Apple processes every payment through its StoreKit, under its own terms and privacy policy. We "
                "never see "
                "your name, Apple Account, payment details or address. Apple gives us only sales reports that do not "
                "show who paid.",
                "Through StoreKit the app contacts the App Store in two cases: when you open the amounts, pay or "
                "bring the surprise back, and when the app starts, to learn whether your Apple Account has made such "
                "payments and whether a new one has gone through. Only the note about the surprise stays on the "
                "phone; the app keeps no record of payments.",
            ]),
            ("Age check", [
                "In some places, such as certain US states, the law wants apps to learn the age of the people who use "
                "them. There the app asks iOS 26.2 or later, each time it starts, whether the owner of the Apple "
                "Account on this device is 18 or older. iOS tells the age group, and may also tell how it was confirmed "
                "and whether parental controls are on. It never tells a date of birth. iOS may ask for your consent "
                "first or show a notification.",
                "The games are the same for every age, so nothing depends on the answer. The app forgets it at once: it "
                "does not store it, put it in a backup or send it to anyone. Elsewhere it does not ask about age.",
            ]),
            ("What the app does not use", [
                "The app does not use location, the camera, the microphone, photos, contacts, motion sensors or "
                "notifications, and does not ask for access to them.",
            ]),
            ("Third parties", [
                "The app contains no third-party code, and we run no servers. Apart from contacting the App Store "
                "for the voluntary payments, the app sends nothing to anyone. Apple handles downloads, updates, "
                "phone backups, the voluntary payments and the age group under Apple’s own privacy "
                "policy.",
                "If you chose in iOS settings to share analytics with app developers, Apple may give us anonymous "
                "crash "
                "reports and aggregated statistics that do not show whom they are about.",
            ]),
            ("Keeping and deleting data", [
                "Data stays on your phone until you delete it. A new game replaces the previous one of the same kind. "
                "Deleting the app removes all games, the copies set aside and the settings from the phone. Whatever "
                "went into a backup of the phone disappears together with that backup. Apple keeps the record of the "
                "payments themselves in the purchase history of your Apple Account.",
                "The app never sends us your data, so there is nothing from the app for us to keep, look up or delete.",
            ]),
            ("Messages to support", [
                "If you write to us, we receive your e-mail address and anything you include (for example, a "
                "screenshot). "
                "We use it only to answer you, and delete the correspondence within 12 months after the question is "
                "resolved, or sooner on request. E-mail is delivered and kept by Apple’s iCloud Mail; we share it "
                "with no one else.",
            ]),
            ("This website", [
                "This website uses no cookies or analytics. It is hosted on GitHub Pages, which may log visitors’ IP "
                "addresses for security under GitHub’s privacy statement. Two "
                "links in the app, on the screen «О приложении» (About), lead here; the phone’s browser opens them.",
            ]),
            ("Children", [
                "The app is not made specially for children, but a child may play it too. It collects no information "
                "about "
                "anyone, including children under 13. There are no ads, no accounts, no chat and no social media "
                "links. "
                "Everything to do with money is behind a multiplication. Please ask a grown-up to write to support.",
            ]),
            ("Your rights", [
                "Privacy laws such as the EU General Data Protection Regulation (GDPR) give you the right to ask what "
                "personal data we hold about you, and to have it corrected or deleted. The app gives us none; the "
                "only data "
                "we may hold is your messages to support. To ask about it or to have it deleted, write to {mail}. "
                "You may "
                "also complain to your local data protection authority.",
            ]),
            ("Changes", [
                "If a future version changes how data is handled, this page will be updated before that version is "
                "released, "
                "and the effective date above will change.",
            ]),
            ("Contact", ["exception games · {mail}"]),
        ]),
}

SUPPORT_TEXT = {
    "ru": dict(
        intro="«Партейка» — нарды, пасьянсы и карточные игры для iPhone от exception games. Соперник — сам телефон.",
        contact_h="Связь",
        contact="Пишите на {mail}. Мы читаем каждое письмо и отвечаем на русском, украинском или английском.",
        bug="Нашли ошибку? Напишите, в какой игре она случилась и что произошло, какой у вас iPhone и какая версия iOS. "
            "Версия игры написана на экране «О приложении». Снимок экрана очень поможет.",
        faq_h="Вопросы и ответы",
        faq=[
            ("Сохранится ли партия, если закрыть приложение?",
             "Да. Партия сохраняется после каждого хода и откроется на том же месте. Последние четыре начатые игры "
             "ждут на первом экране, в разделе «Продолжить», остальные — в своих группах, с пометкой «Продолжить "
             "партию». Если сохранить партию не получается, игра об этом скажет. Обычно на iPhone просто кончилось "
             "место."),
            ("Как начать новую партию?",
             "Нажмите «Заново» вверху экрана и подтвердите: прежняя партия этой игры пропадёт. Когда партия "
             "закончена, нажмите «Новая игра». В «Часах» и «Пьянице» кнопки «Заново» нет: нажмите «До конца» или "
             "«Играть само», а потом «Новая игра»."),
            ("Нажали не туда. Что делать?",
             "Почти всегда поможет «Отменить». В нардах ход можно вернуть, пока вы не нажали «Готово», в пасьянсах — "
             "шаг за шагом до самого начала. В карточных играх нажимайте «Отменить» сразу: через две-три секунды "
             "пойдёт соперник, и ход уже не вернуть. Не вернуть его и тогда, когда открылась новая карта, а в рамми "
             "и канасте — когда карты выложены. В «Часах» и «Пьянице» отменять нечего: там всё решает удача."),
            ("Непонятно, куда ходить.",
             "В нардах и карточных играх подождите немного: игра сама подсветит, чем можно ходить. Во время торговли "
             "она не подсказывает. В пасьянсах, кроме «Часов», нажмите «Подсказка»."),
            ("Где правила?",
             "За кнопкой «?» вверху экрана каждой игры. Пока вы читаете, игра ждёт."),
            ("Правила не такие, как мы привыкли.",
             "У многих игр есть домашние варианты, а здесь выбран один из распространённых. Напишите нам, как играете "
             "вы: это поможет решить, что добавить."),
            ("Телефон подстраивает кости и карты?",
             "Нет. Кости и карты случайны и одинаково честны для обеих сторон, а в ваши карты телефон не "
             "подглядывает. Только "
             "расклады пасьянсов отобраны заранее, чтобы они точно сходились; исключения — паук в четыре масти и "
             "«Часы»."),
            ("Есть ли игра на деньги?",
             "Нет. В приложении нет ставок, фишек и игровых денег. В покере и блэкджеке очки можно только набрать, "
             "проиграть их нельзя."),
            ("Можно ли играть вдвоём или по интернету?",
             "Нет, соперник только телефон. Зато интернет для игры не нужен."),
            ("Как сменить цвет стола?",
             "На первом экране откройте «Оформление». «По календарю» меняет стол вместе с временем года, а можно "
             "выбрать "
             "один вид на весь год."),
            ("Мелко. Можно ли сделать крупнее?",
             "Приложение слушается размера текста из настроек iPhone. На экране самой игры он растёт до определённого "
             "предела, чтобы доска и карты оставались крупными."),
            ("Есть ли реклама или платные игры?",
             "Нет. Все игры бесплатные и без рекламы. Есть только раздел «Поддержать автора»: добровольный разовый "
             "платёж "
             "для тех, кому захочется. Это не подписка. Платёж проводит Apple."),
            ("Поддержали автора, а сюрприза нет.",
             "Если платёж ждёт одобрения, сюрприз появится сам, когда его одобрят. На новом телефоне или после "
             "переустановки "
             "откройте «Поддержать автора», решите пример и нажмите «Я уже поддерживал: вернуть сюрприз». Для этого "
             "нужны "
             "интернет и тот же Аккаунт Apple."),
            ("Как вернуть деньги?",
             "Деньги принимает и возвращает Apple. Запросить возврат можно на сайте "
             "<a href=\"https://reportaproblem.apple.com/\">reportaproblem.apple.com</a>."),
            ("Написано «Покупки на этом телефоне выключены в настройках».",
             "Покупки запрещены в «Экранном времени» iPhone. Играть это не мешает: все игры бесплатные."),
            ("Как перенести партии на новый iPhone?",
             "Вместе со всем телефоном: при переносе данных со старого iPhone или из его резервной копии. Отдельной "
             "синхронизации нет. Удаление приложения стирает партии, поэтому обновляйте его, не удаляя."),
            ("Собирает ли приложение данные?",
             "Нет: ни рекламы, ни аналитики, ни регистрации. Подробнее — в "
             "<a href=\"{privacy}\">политике конфиденциальности</a>."),
            ("Какие телефоны подходят?",
             "iPhone с iOS 18 или новее. Приложение на русском языке."),
        ]),
    "en": dict(
        intro="«Партейка» (Parteyka) is backgammon, solitaires and card games for iPhone by exception games. The app "
              "is in "
              "Russian, and the opponent is the phone itself.",
        contact_h="Contact",
        contact="Write to {mail}. We read every message and answer in English, Ukrainian or Russian.",
        bug="Found a bug? Tell us which game it happened in and what went wrong, which iPhone you have and which version of "
            "iOS. The version of the game is on the screen «О приложении» (About). A screenshot helps a lot.",
        faq_h="Questions and answers",
        faq=[
            ("Is my game kept when I close the app?",
             "Yes. A game is saved after every move and opens where you left it. The last four games you started "
             "wait on the first screen, under «Продолжить» (Continue), the others in their groups, marked "
             "«Продолжить партию» (Continue the game). If a game cannot be saved, the app tells you so. Usually the "
             "iPhone has simply run out of space."),
            ("How do I start a new game?",
             "Tap «Заново» (Start over) at the top of the screen and confirm: the previous game of this kind is "
             "lost. When a game is over, tap «Новая игра» (New game). «Часы» (Clock) and «Пьяница» (Drunkard) have "
             "no «Заново»: tap «До конца» (To the end) or «Играть само» (Play by itself), then «Новая игра»."),
            ("I tapped the wrong thing. What now?",
             "«Отменить» (Undo) helps almost always. In backgammon a move can be taken back until you tap «Готово» "
             "(Done), in "
             "solitaires step by step to the very beginning. In card games tap «Отменить» at once: in two or three "
             "seconds an opponent plays, and the move stays. It also stays once it has brought a new card in sight, "
             "and in rummy and canasta once cards are laid down. In Clock and Drunkard there is nothing to undo: "
             "they are pure luck."),
            ("I don’t know what to do next.",
             "In backgammon and card games wait a moment: the game highlights what you can play. It does not help "
             "while bidding. In solitaires other than Clock tap «Подсказка» (Hint)."),
            ("Where are the rules?",
             "Behind the “?” button at the top of every game’s screen. The game waits while you read."),
            ("The rules are not the ones we are used to.",
             "Many games have house rules, and the app follows one common version. Write to us how you play: it "
             "helps us decide "
             "what to add."),
            ("Does the phone fix the dice or the cards?",
             "No. Dice and cards are random and equally fair to both sides, and the phone never peeks at your cards. "
             "Only the "
             "deals of the solitaires are picked in advance, so that they can be won; the exceptions are Spider with "
             "four "
             "suits and Clock."),
            ("Is there gambling?",
             "No. The app has no bets, no chips and no play money. In poker and blackjack points can only be gained, "
             "never lost."),
            ("Can two people play, or over the internet?",
             "No, the only opponent is the phone. In return, no internet is needed to play."),
            ("How do I change the colour of the table?",
             "Open «Оформление» (Looks) on the first screen. «По календарю» (By the calendar) changes the table with "
             "the "
             "seasons, or you can pick one look for the whole year."),
            ("It is too small. Can it be larger?",
             "The app follows the text size in the iPhone settings. On the screen of a game it grows only up to a "
             "limit, so "
             "that the board and the cards stay large."),
            ("Are there ads or paid games?",
             "No. All games are free and without ads. There is only «Поддержать автора» (Support the author), a "
             "voluntary "
             "one-time payment for those who feel like it. It is not a subscription. Apple processes the payment."),
            ("I supported the author, but there is no surprise.",
             "If the payment is waiting for approval, the surprise appears by itself once it is approved. On a new "
             "phone or "
             "after reinstalling, open «Поддержать автора», solve the multiplication and tap «Я уже поддерживал: "
             "вернуть "
             "сюрприз» (I have already supported: bring the surprise back). This needs the internet and the same Apple "
             "Account."),
            ("How do I get a refund?",
             "Apple takes and returns the money. Ask for a refund at "
             "<a href=\"https://reportaproblem.apple.com/\">reportaproblem.apple.com</a>."),
            ("It says «Покупки на этом телефоне выключены в настройках» (Purchases on this phone are turned off in "
             "the settings).",
             "Screen Time on the iPhone does not allow purchases. You can still play: all games are free."),
            ("How do I move my games to a new iPhone?",
             "Together with the whole phone: when you transfer data from the old iPhone or restore its backup. There "
             "is no "
             "separate sync. Deleting the app erases the games, so update it without deleting it."),
            ("Does the app collect data?",
             "No: no ads, no analytics, no accounts. More in the <a href=\"{privacy}\">privacy policy</a>."),
            ("Which phones are supported?",
             "iPhone with iOS 18 or later. The app is in Russian."),
        ]),
}


def block(part):
    """A paragraph, or a list when the part is one."""
    if isinstance(part, list):
        return "<ul>\n" + "\n".join(f"  <li>{x}</li>" for x in part) + "\n</ul>"
    return f"<p>{part}</p>"


def build(site):
    """`site` is build.py: its address, link and page functions, and the words all pages share."""
    for lang, _ in LANGS:
        ui, name = site.UI[lang], NAME[lang]
        links = [(SUPPORT, ui["support"]), (PRIVACY, ui["nav_privacy"])]
        note = None if lang == MAIN else (TRANSLATION_NOTE[lang], MAIN_VERSION[lang])

        def page(path, title, desc, body):
            site.write(path, lang, f"{title} — {name}", desc, body.replace("{mail}", site.MAIL),
                       nav=links, langs=LANGS, main=MAIN, note=note)

        p = PRIVACY_TEXT[lang]
        sections = "\n".join(f"<h2>{h}</h2>\n" + "\n".join(map(block, parts)) for h, parts in p["sections"])
        page(PRIVACY, ui["privacy"], p["summary"], f'''
<h1>{ui["privacy"]}<span class="sub">{name}</span></h1>
<p class="meta">{p["effective"]}: {UPDATED[lang]}</p>
<p>{p["intro"]}</p>
<p class="summary">{p["summary"]}</p>
{sections}''')

        s = SUPPORT_TEXT[lang]
        privacy_link = site.rel(site.url(SUPPORT, lang, MAIN), site.url(PRIVACY, lang, MAIN))
        faq = "\n".join(f"  <dt>{q}</dt>\n  <dd>{a.replace('{privacy}', privacy_link)}</dd>" for q, a in s["faq"])
        page(SUPPORT, ui["support"], s["intro"], f'''
<h1>{ui["support"]}<span class="sub">{name}</span></h1>
<p>{s["intro"]}</p>
<h2>{s["contact_h"]}</h2>
<p>{s["contact"]}</p>
<p>{s["bug"]}</p>
<h2>{s["faq_h"]}</h2>
<dl class="faq">
{faq}
</dl>''')
    return len(LANGS) * 2
