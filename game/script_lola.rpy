
default met_lola = False

# Topic tracking
default lola_topics = {
    "kirill": False,
    "social_anxiety": False,
    "personal_life": False,
    "immgiration": False,
    "future_plans": False,
    "hobbies": False
}

default lola_topic_unlocked = {
    "kirill": True,           # Always available
    "social_anxiety": True,   # Always available
    "immgiration": False,     # Unlocked after social anxiety discussion (if correct)
    "personal_life": False,   # Unlocked after social anxiety
    "future_plans": False,    # Unlocked after kirill
    "hobbies": False          # Unlocked after personal life
}

label meet_lola:
    # LOLA - first meeting at the campfire of the zendo
    $ met_lola = True

    show lola default at fix_cut_off_bottom with moveinleft
    lola "О... привет... извините, пожалуйста..."

    show lola worried at fix_cut_off_bottom

    lola "Здесь... здесь очень... много людей, правда?"
    show lola shy
    lola "Я... я немного... как бы это сказать... волнуюсь."
    lola "Кирилл - это мой парень - он сказал, что здесь будет интересно..."
    lola "А вы... извините, если можно... вы давно здесь? Просто я не очень хорошо разбираюсь во всех этих..."
    lola "фестивальных вещах. И костюм... наверное, выглядит глупо, да?"
    lola "Кирилл куда-то ушел за водой"
    lola "а я... я не очень люблю оставаться одна тута..."

    menu:
        "Да, ты странненькая...":
            $ lola_trust -= 4
            $ lola_anexiety += 5

            show lola anxious
            lola "Ой... извините... я... я знаю..."
            "Лола краснеет, опускает взгляд и еще сильнее сжимает хвостик"
            lola "Кирилл тоже иногда говорит, что я... что я не такая, как все."
            lola "Просто я... я не очень умею... общаться с людьми."
            lola "И костюм... да, наверное, правда выглядит нелепо..."
            lola "Я просто... не знаю, как себя вести на таких мероприятиях."
            show lola laugh
            lola "И кажется я еще немного подкурилась..."
            lola "Извините, пожалуйста, что... что я такая странная."
            show lola calm_smile
            lola "Может, мне лучше... лучше пойти поискать Кирилла?"
            lola "Не хочу вас беспокоить своей... ну... странностью..."
        
        "Нет, все нормально, я тоже не очень люблю большие компании.":
            $ lola_trust += 7

            show lola calm_smile
            "глаза немного загораются от облегчения, но все еще нервно вертит хвостик"
            lola "Правда? Ой, как хорошо... извините, просто... просто так приятно встретить кого-то, кто понимает..."
            show lola thinking
            lola "А то я все время думаю, что со мной что-то не так... Кирилл говорит, что нужно больше общаться с людьми, но мне так сложно... Особенно когда вокруг столько... энергии, музыки, всего этого..."
            show lola happy
            lola "Хотя... если честно... эти огоньки очень красивые... я обожаю всякие гирлянды и огни... от них как-то спокойнее становится..."
            show lola thinking
            lola "А вы... пожалуйста, извините за вопрос... вы тоже с кем-то приехали? Или... как вы справляетесь с... ну, со всем этим? Может быть, у вас есть какие-то... советы?"
            lola "Просто я не хочу расстроить Кирилла... он так старался, чтобы мне здесь понравилось..."

            $ lola_discussed_kirill = False
            $ lola_discussed_social_anxiety = False
            jump lola_main_talk_menu

# ===================================================
# CONCISE LOLA CONVERSATION SYSTEM
# ===================================================


label lola_main_talk_menu:

    show lola calm_smile at fix_cut_off_bottom

    if DEBUG:
        "[lola_trust] trust, [lola_anexiety] anxiety"

    python:
        menu_items = []
        
        # Only show undiscussed, unlocked topics
        if is_topic_unlocked("lola", "kirill") and not has_discussed_topic("lola", "kirill"):
            menu_items.append(("Давай поговорим о Кирилле. И ваших с ним отношениях.", "lola_kirill_topic"))

        if is_topic_unlocked("lola", "social_anxiety") and not has_discussed_topic("lola", "social_anxiety"):
            menu_items.append(("Обсудить как справляться с тревогой и социальными ситуациями.", "lola_social_anxiety_topic"))

        if is_topic_unlocked("lola", "personal_life") and not has_discussed_topic("lola", "personal_life"):
            menu_items.append(("Расскажи еще о себе, о своей жизни. О хобби которые ты упоминала...", "lola_personal_life_topic"))

        if is_topic_unlocked("lola", "immgiration") and not has_discussed_topic("lola", "immgiration"):
            menu_items.append(("Не забывай что переезд это тоже тяжелый опыт!", "lola_immgiration_topic"))

        if is_topic_unlocked("lola", "future_plans") and not has_discussed_topic("lola", "future_plans"):
            menu_items.append(("Какие у тебя планы на будущее?", "lola_future_plans_topic"))
        
        if is_topic_unlocked("lola", "hobbies") and not has_discussed_topic("lola", "hobbies"):
            menu_items.append(("Чем ты увлекаешься в свободное время?", "lola_hobbies_topic"))
        
        # Always available exit
        menu_items.append(("(закончить разговор)", "lola_conversation_end"))
    
    call screen dynamic_lola_menu(menu_items)

screen dynamic_lola_menu(items):
    style_prefix "choice"
    vbox:
        xalign 0.5
        yalign 0.5
        for item_text, item_target in items:
            textbutton item_text action [Hide("dynamic_lola_menu"), Jump(item_target)]

# Topic handlers
label lola_kirill_topic:

    show lola thinking at fix_cut_off_bottom
    lola "О... Кирилл... он... он очень хороший..."
    show lola anxious at fix_cut_off_bottom
    lola "Просто... просто иногда я думаю... а вдруг я ему не подхожу? Он такой... уверенный в себе, общительный, а я... ну вы видите..."
    show lola worried at fix_cut_off_bottom
    lola "Я постоянно боюсь сказать что-то не то... или сделать что-то неправильно... А он содержит меня сейчас, потому что я не работаю, и мне так... так стыдно иногда..."
    show lola shy at fix_cut_off_bottom
    lola "Он привез меня сюда, сказал, что мне нужно больше... социализироваться, как он говорит... Но я боюсь, что разочарую его... Что он поймет, что я слишком... слишком странная для него..."
    show lola anxious at fix_cut_off_bottom
    lola "А что если он встретит здесь кого-то более... более нормального? Кто не боится микроволновки и умеет пользоваться всякими гаджетами? Кто не носит глупые костюмы и не прячется от людей?"
    show lola worried at fix_cut_off_bottom
    lola "Извините... я, наверное, слишком много говорю..."

    menu:
        "Отношения - это про принятие друг друга, а не про изменение":
            $ lola_trust += 5
            $ lola_anexiety -= 3
            show lola surprised at fix_cut_off_bottom
            lola "Вы... вы правда так думаете?"
            lola "Просто иногда кажется, что я должна быть кем-то другим, чтобы заслужить любовь..."

        "Может, стоит найти работу и стать более независимой?":
            $ lola_trust += 2
            $ lola_anexiety += 2
            show lola thinking at fix_cut_off_bottom
            lola "Да... наверное, вы правы... Просто я так долго сидела дома, что теперь всё кажется таким сложным..."

        "Кирилл привез тебя сюда, значит, ты ему дорога":
            $ lola_trust += 3
            $ lola_anexiety -= 2
            show lola calm_smile at fix_cut_off_bottom
            lola "Спасибо... мне приятно это слышать. Может быть, я просто слишком накручиваю себя..."

        "Блин, что то ты прям заморачиваешься.":
            $ lola_trust -= 3
            $ lola_anexiety += 5
            show lola anxious at fix_cut_off_bottom
            lola "Ой... извините... я... я знаю..."
            show lola worried at fix_cut_off_bottom

    $ mark_topic_discussed("lola", "kirill")
    $ unlock_topic("lola", "future_plans")
    jump lola_main_talk_menu

label lola_social_anxiety_topic:

    pov "А ты замечаешь как много ты тревожишься?"
    show lola anxious at fix_cut_off_bottom
    lola "Да... да, я... я знаю, что очень много тревожусь..."
    lola "Кирилл тоже постоянно говорит мне об этом... Он говорит \"Лола, ты слишком много переживаешь\", но я... я не могу остановиться..."
    show lola worried at fix_cut_off_bottom
    lola "Я даже когда готовлю - единственное, что у меня хорошо получается - я разговариваю с едой, потому что так спокойнее... Или с котиками, когда их вижу... Они не осуждают..."
    
    lola "Наверное, со стороны это выглядит... глупо? Что я постоянно что-то теребю, кусаю пальцы, извиняюсь даже когда нужно передать соль..."
    lola "В России было легче... там все было знакомо... А здесь все новое, и я... я боюсь сделать что-то не так... Боюсь, что люди подумают, что я странная..."
    show lola shy at fix_cut_off_bottom

    menu:
        "Тревога, не делает тебя хуже других":
            $ lola_trust += 3
            $ lola_anexiety -= 3
            show lola surprised at fix_cut_off_bottom
            lola "Правда? Вы... вы не думаете, что это отталкивает людей?"
            
        "Многие люди тревожатся, ты не одна такая":
            $ lola_trust += 5
            $ lola_anexiety -= 1
            show lola calm_smile at fix_cut_off_bottom
            lola "Спасибо... иногда кажется, что все вокруг такие уверенные..."
            
        "Готовка - это прекрасное хобби, не принижай себя":
            $ lola_trust += 4
            $ lola_anexiety -= 4
            show lola happy at fix_cut_off_bottom
            lola "Ой... спасибо... никто раньше так не говорил..."

    show lola thinking
    lola "Пожалуйста, скажите... это... это очень заметно? Что я такая... тревожная?"
    menu:
        "Если честно, это очень заметно. Я даже переживаю за тебя немного.":
            pov "Ты считаешь что есть вообще выход из этого состояния? ты думала что мы все в конечном итоге проиграем эту жизнь... Она закончится у всех в конце концов."
            pov "Не кажется тебе что лучше хотя бы кайфонуть по пути?"

            show lola anxious at fix_cut_off_bottom
            lola "О... ой нет... пожалуйста, не говорите так..."
            lola "Я... я не думаю о таких... о таких страшных вещах... Или стараюсь не думать..."
            show lola worried at fix_cut_off_bottom
            lola "Может быть... может быть, есть другие способы... \"кайфонуть\", как вы говорите? Я... когда я готовлю что-то вкусное для Кирилла, и он улыбается... или когда вижу котенка на улице... или вот эти огоньки..."
            "указывает на гирлянды, голос становится совсем тихим"
            lola "Мне кажется, если я буду думать о... о том, что все закончится... я вообще не смогу выйти из дома... Я и так уже боюсь стольких вещей..."
            show lola shy at fix_cut_off_bottom
            lola "Извините... я знаю, что я странная... и что слишком много тревожусь... Но я... я хочу верить, что можно найти что-то хорошее даже когда страшно... Даже если я не очень хорошо умею это делать..."
            lola "Вы... вы правда думаете, что нет другого выхода? Кроме... кроме того, о чем вы говорили раньше?"
            pov "А как тогда еще выйти из этого цикла? Из зацикленности на тревоге?"
            pov "Ты просто немного сейчас ведешь себя как программа которой задали тревожиться, а не как реальный человек. Которому этот механизм должен помогать..."

            show lola thinking at fix_cut_off_bottom
            lola "Как... как программа?"
            lola "Я... я никогда не думала об этом так..."
            show lola worried at fix_cut_off_bottom
            lola "Вы знаете... в клинике я видела людей с паническими атаками, с фобиями... И я знала, какие препараты помогают, какие техники дыхания... Но для себя... для себя я как будто забыла все это..."
            show lola thinking at fix_cut_off_bottom
            lola "Может быть... может быть, вы правы? Что я как будто... застряла в этом? Кирилл тоже говорил что-то похожее... что я \"накручиваю себя\"..."
            lola "Просто... просто когда я переехала сюда, все стало таким незнакомым... и я, наверное, решила, что тревога поможет мне быть осторожнее? Но она... она же не помогает, правда?"
            show lola surprised at fix_cut_off_bottom
            lola "В России я тоже волновалась, но... но не настолько... Что со мной произошло?"

            menu:
                "Возможно, ты просто адаптируешься к новой среде через тревогу":
                    $ lola_trust += 3
                    $ lola_anexiety -= 2
                    show lola thinking at fix_cut_off_bottom
                    lola "Адаптация... да, может быть... Но как найти более здоровые способы?"
                    
                "Ты врач, у тебя есть знания - примени их к себе":
                    $ lola_trust += 5
                    $ lola_anexiety -= 4
                    show lola calm_smile at fix_cut_off_bottom
                    lola "Вы правы... я же знаю эти техники... Просто забыла применить их к себе."
                    
                "Может, стоит вернуться к работе? Помогать другим":
                    $ lola_trust += 4
                    $ lola_anexiety -= 1
                    show lola happy at fix_cut_off_bottom
                    lola "Да... когда я помогала пациентам, я чувствовала себя нужной и уверенной..."
            $ unlock_topic("lola", "immigration")
            if DEBUG:
                "Topic UNLOCKED: immgiration"
        "Честно говоря, не очень заметно. Не подумал бы что ты много тревожишься.":
            # Пропускаем всю ветку про тревогу
            $ lola_trust -= 1
            $ lola_anexiety -= 2
            show lola surprised at fix_cut_off_bottom
            lola "Правда? Ой... а мне казалось, что это бросается в глаза..."
            lola "Может быть, я просто слишком сосредоточена на своих переживаниях..."

    $ mark_topic_discussed("lola", "social_anxiety")
    $ unlock_topic("lola", "personal_life")
    jump lola_main_talk_menu

label lola_personal_life_topic:
    $ mark_topic_discussed("lola", "personal_life")

    $ unlock_topic("lola", "hobbies")
    jump lola_main_talk_menu


label lola_immgiration_topic:

    pov "Да, переезд это правда очень тяжело и давяще... Ты теряешь близкие связи с которыми ты связана была... Ты потеряла свою работу, но это все не повод давать одной стратегии жизни захватить тебя?"
    
    show lola thinking at fix_cut_off_bottom
    lola "Да... да, вы правы... Я... я потеряла очень много..."
    lola "Мою работу в клинике... там я чувствовала себя полезной, знала, что делаю... Моих подруг... мою маму, которая всегда знала, что сказать... Даже привычные магазины, где я знала каждый уголок..."
    lola "И теперь Кирилл - он единственное знакомое, что у меня есть... Поэтому я так боюсь его потерять... Он как... как единственный якорь в этом новом мире..."
    lola "Но я же... я же умею готовить... я знаю про лекарства, про то, как помочь людям... Раньше я могла поговорить с пациентами, успокоить их..."
    lola "Просто... просто сейчас я как будто забыла, кто я такая, кроме как \"девушка, которая боится всего\"..."
    show lola calm_smile at fix_cut_off_bottom
    lola "А что... что можно сделать? Как... как вспомнить себя настоящую?"

    menu:
        "Начни с малого - используй свои навыки здесь и сейчас":
            $ lola_trust += 4
            $ lola_anexiety -= 3
            show lola surprised at fix_cut_off_bottom
            lola "Здесь? На фестивале? Но как..."
            lola "Хотя... может быть, если кому-то станет плохо... или просто поговорить с кем-то, кто тревожится..."
            
        "Твоя профессия - это часть твоей личности, которую никто не отнимет":
            $ lola_trust += 5
            $ lola_anexiety -= 4
            show lola happy at fix_cut_off_bottom
            lola "Да... да, это правда... Знания остались со мной... Опыт тоже..."
            
        "Может, стоит найти русскоязычное сообщество в новом городе?":
            $ lola_trust += 3
            $ lola_anexiety -= 2
            show lola thinking at fix_cut_off_bottom
            lola "Не думала об этом... Было бы приятно услышать родную речь..."

    pov "Есть много всего. наверное поиск этого и называется жизнь в конечном итоге!"

    show lola thinking at fix_cut_off_bottom
    lola "Да... поиск себя..."
    lola "Знаете... когда я готовлю, я иногда экспериментирую... добавляю что-то новое, разговариваю с едой... \"Ну давай, попробуем что-то другое\"... И получается вкусно..."
    lola "А здесь я как будто... забыла про эксперименты... Решила, что нужно только прятаться и извиняться..."
    show lola happy at fix_cut_off_bottom
    lola "Может быть... может быть, мне стоит попробовать что-то новое? Не обязательно сразу... то, что вы предлагали... но что-то... свое?"
    show lola curious at fix_cut_off_bottom
    lola "А вы... как вы поняли, что со мной что-то не так? Что я как будто \"застряла\"? Просто... интересно... может быть, у вас тоже был такой период?"
    lola "Извините за вопрос... если не хотите отвечать..."

    menu:
        "Я заметил, что ты постоянно извиняешься и принижаешь себя":
            $ lola_trust += 1
            $ lola_anexiety -= 1
            show lola surprised at fix_cut_off_bottom
            lola "Правда так заметно? Я даже не осознавала этого..."
        "Твоя энергия изменилась, когда ты заговорила о готовке":
            $ lola_trust += 1
            $ lola_anexiety -= 1
            show lola happy at fix_cut_off_bottom
            lola "Да! Готовка - это единственное, где я чувствую себя собой..."
        "Не, я просто чувствую, когда люди застревают в тревоге":
            show lola thinking at fix_cut_off_bottom
            lola "Понимаю... Спасибо, что помогаете мне увидеть это..."

    pov "Да, и конечно же мы с тобой в одной лодке в этом плане. Пришлось тоже адаптироваться."

    call adaptation_conversation


    $ mark_topic_discussed("lola", "immgiration")
    jump lola_main_talk_menu


label lola_future_plans_topic:
    $ mark_topic_discussed("lola", "future_plans")
    $ lola_trust += 1
    if lola_anexiety > 40:

        lola "Планы на будущее... Это сложная тема для меня."
        lola "Хочется мечтать, но реальность вносит коррективы."

        menu:
            "О чём ты мечтаешь?":
                lola "О стабильности. О гармоничных отношениях."
            "Что мешает реализовать планы?":
                lola "Чаще всего - я сама себе мешаю."
    else:
        $ loca_trust += 2
        lola "Я думаю о будущем, но оно кажется таким неопределённым."
        lola "Хочется найти своё место в этом мире."
        pov "Какие у тебя цели?"
        lola "Хочу найти работу, которая приносит радость."
    jump lola_main_talk_menu

label lola_hobbies_topic:
    $ mark_topic_discussed("lola", "hobbies")
    $ lola_trust += 1
    lola "Я люблю читать и писать в дневнике."
    lola "Это помогает разобраться в себе."

    menu:
        "Какие книги предпочитаешь?":
            lola "Психологию, философию. Всё о человеческой природе."
        "Дневник помогает?":
            
            lola "Да, мысли становятся более понятными."
    
    jump lola_main_talk_menu

label lola_conversation_end:
    show lola calm_smile
    lola "Спасибо за разговор."
    return


label help_lola_find_kirill:
    show lola worried at fix_cut_off_bottom
    lola "Фух.. Кажется меня отпускает..."
    lola "Я думаю он мог уйти в бар. Может сходите со мной?"

    show lola thinking at fix_cut_off_bottom
    lola "Как дойдем туда можно и разделится. Эта локация называется бимбо-бар."
    lola "Там еще все такое розовое и пушистое... Может и вам понравится."
    lola "Хотя Кирилл вряд ли любит этот стиль, но это все же бар!"

    menu:
        "Пойдем вместе его поищем.":
            jump agree_to_help_lola

    return


label agree_to_help_lola:
    show lola shy at fix_cut_off_bottom:
        linear 2 xpos 0.5 zoom 1.1
    lola "Ой, извините, пожалуйста... я не хотела вас обременять... но если можно... я бы очень... очень была бы благодарна..."
    lola "Просто я... я плохо ориентируюсь здесь, все эти палатки и... и так много людей кругом. А одной мне... мне немножко страшновато."
    lola "Кирилл высокий, в черной футболке... и у него такие... кудрявые волосы..."
    lola "Он обещал быстро вернуться, но уже довольно долго нет... Может, он... может, он встретил кого-то интереснее и..."
    lola "Ой, извините... не нужно об этом. Спасибо вам большое за помощь... если это, конечно, не слишком много беспокойства..."
