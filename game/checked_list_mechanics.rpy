# ===================================================
# CHECKLIST MENU IMMEGRATION ADAPTATION
# ===================================================

# Variables to track selected items
default job_loss_selected = False
default breakup_selected = False
default friends_loss_selected = False

label adaptation_conversation:
    pov "Да, и конечно же мы с тобой в одной лодке в этом плане. Пришлось тоже адаптироваться."
    
    # Show the checklist screen
    call screen life_challenges_checklist
    
    # Process the selections
    python:
        selected_challenges = []
        if job_loss_selected:
            selected_challenges.append("job_loss")
        if breakup_selected:
            selected_challenges.append("breakup")
        if friends_loss_selected:
            selected_challenges.append("friends_loss")
    
    # Respond based on selections
    if len(selected_challenges) == 0:
        pov "Ну, может мне повезло больше..."
    else:
        pov "Мне пришлось столкнуться с:"
        
        if job_loss_selected:
            pov "Потерей работы и поиском новой."
        if breakup_selected:
            pov "Расставанием..."
        if friends_loss_selected:
            pov "Потерей друзей."
        
        pov "Но это сделало меня сильнее."
    
    return

# Custom screen for checklist
screen life_challenges_checklist():
    modal True
    
    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 400
        
        vbox:
            spacing 20
            xalign 0.5
            
            text "С чем тебе пришлось столкнуться?" size 24 xalign 0.5
            
            null height 20
            
            # Checkbox items
            hbox:
                spacing 10
                if job_loss_selected:
                    textbutton "☑ Потеря работы и поиск новой" action ToggleVariable("job_loss_selected")
                else:
                    textbutton "☐ Потеря работы и поиск новой" action ToggleVariable("job_loss_selected")
            
            hbox:
                spacing 10
                if breakup_selected:
                    textbutton "☑ Расставание.." action ToggleVariable("breakup_selected")
                else:
                    textbutton "☐ Расставание.." action ToggleVariable("breakup_selected")
            
            hbox:
                spacing 10
                if friends_loss_selected:
                    textbutton "☑ Потеря друзей" action ToggleVariable("friends_loss_selected")
                else:
                    textbutton "☐ Потеря друзей" action ToggleVariable("friends_loss_selected")
            
            null height 30
            
            # Confirm button
            textbutton "Продолжить" action Return() xalign 0.5
