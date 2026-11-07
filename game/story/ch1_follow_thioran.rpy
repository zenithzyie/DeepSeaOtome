
#BRANCH - FOLLOW THIORAN
#pro and anti mermaid don't matter here
label ch1_followthioran:
    hide screen notify2
    hide jorunn glee with moveoutright
    show thioran at Position(xpos=0.45)
    with move
    $ config.side_image_tag = "june"
    "Perhaps the prince would be kind to someone in need?"
    "Alright, [y]! It's now or never!"
    "With all the might I can muster, I push my way through the current towards him."

#    show thioran angry:
#        subpixel True
#        pos (0.13, 1.13) zoom 1.0
#        linear 0.36 pos (0.38, 1288) zoom 2.0
#    with Pause(0.46)
#    show thioran angry:
#        pos (0.38, 1288) zoom 2.0


    show thioran angry:
        subpixel True xzoom 1.0
        pos (0.45, 1.13) zoom 1.0
        linear 0.36 pos (0.42, 1.63) zoom 1.6
    with Pause(0.46)
    show thioran angry:
        pos (0.42, 1.63) zoom 1.6
    window auto show


    #SCREEN SHAKE

    up "What-" with vpunch
    show thioran shocked with dissolve

    "The prince is rather intimidating up close! He's not going to eat me, is he?"

    y "{i}Blub blub blub!!{/i}"

    "Please help me! If I stay out in this storm I'll die!"

    "If only I could speak real words!"

    "Strangely enough, he pauses as if he can understand what I'm saying."

    guard "Your Highness? Is something the matter?"

    show thioran neutral with dissolve
    up "No. It's nothing."

    "With a surprising amount of gentleness, he tucks me close to his body."

    "Is he shielding me from view?"

    up "Let's go."

    "Thank goodness. Looks like I made the right choice after all."

    "The prince swims forward, taking me with him."

    menu:
        "I'm nested in the princely merman's hands..."
        "Look through.":
            $ settleback = False
            "I swim forward to peer through the prince's fingers."
            "It looks like we're swimming deeper into the ocean. Foliage and sand whip past us. He's going quite fast!"

        "Settle back.":
            $ prince_points += 1
            $ settleback = True
            "My exhaustion wins over and I lean back against the merman, desperate for a moment of rest."
            "I must be held somewhere against his chest. I can feel his heartbeat, going strong and steady."
            if promermaid >= antimermaid:
                "It's rather comforting."
            if antimermaid > promermaid:
                "It's oddly comforting."

#SCENE CHANGE - Capital City (zoomed in)
    $ config.side_image_tag = "june"
    scene bg black with dissolve
    "Some time passes, and the prince suddenly stops, jostling me from my thoughts."
    "Is that...light seeping through his fingers?"

    if settleback:
        "Intrigued, I swim a bit closer to get a better look."
    else:
        pass

#zoom
    window auto hide
    scene bg_marislumina:
        fit "contain"
        xalign 0.5
        subpixel True
        zoom 1.05
        linear 1.75 zoom 1.0
    with dissolve
    with Pause(1.75)

    play music bgm_capital volume 0.8
    scene bg_marislumina day:
        fit "contain"
    with dissolve

    ny neutral fish "Are we really at the bottom of the ocean? How can it be so bright here?"

    "This must be where the mermaids live. It's beautiful."

    "If only I could capture this sight in a photo! No one on land would ever believe such a place exists down here."

    show thioran neutral at thioran_center
    with dissolve
    up "Go on ahead to make a report on the storm. I shall return to the palace shortly."

    guard "Yes, my prince."

    "The guard bows and swims away."

    "Now that we're alone, the prince relaxes his hands around me."

    show thioran smile
    with dissolve
    up "You're safe now. The storm can't reach us in the city."

    show thioran frown
    with dissolve
    up "How did you end up here? Did you get separated from your school?"

    y "Blub..."

    if promermaid >= antimermaid:
        "Something like that..."
    if antimermaid > promermaid:
        "You have no idea..."

    up "I suppose that makes two of us."

    "Can he really understand me?"

    menu:
        "Maybe I should try saying something..."
        "\"Hello? Can you hear me...?\"":
            y "Blub...{w=0.2}blub...?"

        "\"A siren did this to me!\"":
            y "Blub blub blub!"

        "\"HELP ME!!!\"":
            y "BLUB BLUB!!!" with screenShake

    show thioran shocked
    with dissolve
    up "Is something the matter?"

    up "Are you sick? Injured?"

    "...Apparently not."

    show thioran neutral
    with dissolve
    "The prince inspects me carefully."

    up "Hold still for a moment."

    "He gently pulls something from my fins."

    "Is that...crystal? It must have come from the siren's cave."

    show thioran frown
    with dissolve

    up "..."

    up "What did you run into out there?"

    "The prince begins to move with newfound purpose."

#    scene bg_marislumina day:
#        fit "contain"
#    show thioran frown at thioran_center
#    with fade

    "The city is bustling, but he avoids the crowds in favor of swimming through a quieter area."

    "All I can do is stay between his hands."

    scene bg black
    with fade

    "Eventually, we arrive at the tallest structure, which must be the castle."

#SCENE CHANGE - Throne Room
    window auto hide
    scene bg throneroom:
        fit "contain"
        xalign 0.5
        subpixel True
        zoom 1.05
        linear 1.75 zoom 1.0
    with dissolve
    with Pause(1.75)
    scene bg throneroom:
        fit "contain"
    "Our final destination - a grand throne room."
    ny neutral fish "What a sight..."
    "Light is pouring through the open windows."

    $ speaking_char = "all"
    show cetus neutral at cetus_center:
        xzoom -1
    with dissolve
    "A merman is waiting on the throne at the end of the room."
    $ speaking_char = "all"
    show cetus neutral at cetus_right:
        xzoom -1
    show thioran neutral at thioran_left
    with dissolve

    show cetus shocked with dissolve
    "He holds himself proudly, but he abandons this as soon as he sees the prince."

    ucetus "Prince Thioran! Where have you been?"

    show thioran frown
    p "Uncle Cetus. It has been a long day. You will have to forgive my impropriety."

    "Uncle? Does this mean that he's royalty too?"

    c "The storm takes both pauper and prince alike. You know this."

    p "...I do."

    "Cetus shakes his head and sighs."

    show cetus neutral

    c "No matter. As long as you're safe."

    c "Now, what troubles you? You look as though you've swallowed an urchin."

    p "It's just-{w=0.2} here. I found her near the storm."

    "He carefully holds me up to his uncle."

    c "Oh...? Find another pet for yourself out there, nephew?"

    c "You know you don't need my permission to keep her."

    p "There's something unusual about this one. I found shards caught in her fins."

    c "Ah, a brave survivor of the storm. How fortunate that you've rescued her."

    p "It wasn't normal debris. I suspect it might have been magical in nature."

    p "And I feel...drawn to her. {w}In a way I can't quite explain."

    "Drawn to me?"

    p "Will you take a look, Uncle?"

    c "...Very well."

    y "Blub!"

    $ speaking_char = "Cetus"
    "Cetus slowly approaches me, his brows furrowing."
    "It almost feels like he's staring right through me."
    c "Hmm?"
    "This would be a rather inappropriate gaze if I were still a human."
    c "Let me take a closer look."
    menu:
        "Stay very still.":
            #(+1 cetus)
            $ cetus_points += 1
            "I'd better hold still. Maybe he can help me return to normal?"

        "Look back.":
            #(+1 thio)
            $ prince_points += 1
            "I glance back over at Prince Thioran. He gives me the slightest of nods."
            show thioran smile
            p "It's alright."
            "Well, if the prince says it's fine..."
            show thioran neutral

    $ speaking_char = "Cetus"

    "I brace myself as Cetus reaches for me, but his hands are clinical as they brush over my fins."
    c "What an interesting little thing."
    show thioran frown
    p "What do you see, Uncle?"
    c "Where did you find her?"
    p "...By the outskirts. She swam up to me when the storm began."
    c "Well, you've always had a knack for finding curious things."
    c  "This fish is cursed."
    "That's right! Thank goodness he can tell."
    "If only I hadn't fallen for that sea witch's music..."
    p "Cursed? How could that...?"
    p "Is there anything you can do?"
    c "Possibly. You may wish to swim back, Prince Thioran."
    "Cetus's hands begin to glow."
    "His hands move like the conductor of an orchestra, and strings of magic entwine themselves around my body."
    "Really? Just like that? I'll finally be free from this nightmare!"
    "Wait...{w} what will happen if I turn back into a human underwater?"
    "A tingling feeling runs throughout my body. I feel as though I am being stretched uncomfortably tight."
    y "{i}Blub! Blub!{/i}"
    "No! I'll drown! I don't want to die like this!"
    show thioran shocked with dissolve
    p "Wait a moment, Uncle. There's something wrong."
    play sound "audio/sfx_CetusCastMagic.ogg" volume 0.6
    "But Cetus does not stop his spell, and the magic crescendos in kind."
    scene bg black with dissolve
    "I squeeze my eyes shut. All I can do is prepare for the worst."

    #if no hunter points
    if hunter_points == 0:
        "Grandfather...!"
    #if hunter points
    else:
        "Grandfather...! Hunter!"

    "Then, all at once the discomfort disappears. {w}An odd sort of warmth rushes over me instead, as gentle as silk on my skin."
    "I open my eyes."

    call ch2_followthio from _call_ch2_followthio

    #"The strings have disappeared, and all that is left is me and the effects of Cetus' spell."

    scene bg white with hpunch
    jump endofdemo
