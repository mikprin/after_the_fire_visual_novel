# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

init python:
    DEBUG = True  # Set to False for production

transform fix_cut_off_bottom:
    xalign 0.2   # Align to left side
    ypos 1.2       # Move closer to bottom
    yanchor 1.0     # Anchor at bottom of image
    zoom 0.7       # Make smaller if needed

# The game starts here.

label start:

    # TODO заремиксить засыпай сюда.

    scene bg zendo_campfire
    $ current_camp = "zendo_campfire"

    "Ты приходишь в себя..."

    "Похоже, ты в каком-то лесу. Рядом горит костер, У него собрались люди."

    "Они приветливо кивают тебе. Улыбаются. Но как будто ты их немного удивляешь."

    show fox care

    fox "Привет! Ты в безопасном месте. Меня зовут Стрелка."

    show fox happy

    fox "Смотри, интерфейс нарисовался. Похоже, ты герой чьей-то истории."

    fox "Для сюжета мне нужен идентификатор. Какой тег пришить к реальности?"

    show fox care
    
    $ povname = renpy.input("Как тебя зовут?", length=32)
    $ povname = povname.strip()

    if not povname:
        $ povname = "Гость"  # Default name if none provided
        fox "Хорошо, пока буду звать тебя [name]."
    else:
        fox "Классно, [povname]. Проверим, что это не баг, а фича."

    menu:
        fox "Местоимения? (можно пропустить)"
        
        "Он/его":
            $ pronoun = "он"
        "Она/её":
            $ pronoun = "она"
        "Они/их":
            $ pronoun = "они"

    fox "Понятно, буду обращаться правильно."
    fox "В целом по тебе всё и так ясно. Но всякое бывает."
    
    show fox happy
    fox "Это Zendo — тихое место. Мы не лечим, мы наливаем чай и делаем паузы между мыслями."
    fox "Отлично. Ночь только начинается."
    show fox serious
    fox "Краткая сводка реальности:"
    # fox "Немного правил реальности: выборы — это диалоги и те с кем ты хочешь поболтать, сохранение — это чай."
    show fox teasing
    fox "Смерть невозможна. Максимум — потеря предмета «самоирония»."
    show fox care
    # fox "До Сожжения осталось несколько кругов у костра. Успеешь походить по лагерям, поболтать, собрать пару смыслов."
    
    fox "Ночь только начинается. До вечера можно ходить по кемпам, болтать с людьми, таскать вкусности и смыслы."

    fox "А вечером — Сожжение: большой ритуал обнуления. После него эта глава закончится."

    hide fox

    call point_click_scene
    # call meet_leksa # script_leksa.rpy file

label point_click_scene:
    
    # call meet_lola # script_lola.rpy file
    # TODO point and click tutorial
    # show fox serious
    # fox "Ещё одна штука про реальность."
    # show fox care
    # fox "Здесь {i}point & click{/i}: смотри по сторонам и кликай на людей или места."
    # fox "Лица будут появляться и исчезать, темы — открываться и закрываться."
    # show fox serious
    # fox "И да — ты не успеешь поговорить со всеми. Это нормально. Как и в жизни."
    
    # if not renpy.seen_label("tutorial_point_and_click"):
    #     menu:
    #             "Да, коротко":
    #                 jump tutorial_point_and_click
    #             "Пропустить":
    #                 pass

    # return


    # scene bg living_room
    
    # Show the character selection screen
    call screen character_selection_basic
    
    # This will be called when returning from conversations
    jump point_click_scene

# Basic character selection screen
screen character_selection_basic():
    # Background characters (always visible)
    # add "leksa default" xpos 200 ypos 300
    # add "lola default" xpos 500 ypos 280
    # add "charlie_normal" xpos 800 ypos 320
    # add "diana_normal" xpos 1100 ypos 290

    imagebutton:
        xpos 0.1 ypos 300
        idle "leksa default"
        hover "leksa highlighted"
        action [Hide("character_selection_basic"), Jump("meet_leksa")]

    imagebutton:
        xpos 0.5 ypos 280
        idle "lola default"
        hover "lola highlighted"
        action [Hide("character_selection_basic"), Jump("meet_lola")]

    # # Exit button
    # textbutton "Leave Room":
    #     xalign 0.95 yalign 0.05
    #     action [Hide("character_selection_basic"), Jump("exit_room")]
