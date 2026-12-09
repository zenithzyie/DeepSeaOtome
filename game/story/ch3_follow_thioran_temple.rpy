label ch3_office_temple:
##This is the beginning of the Cetus Office continuation, after June visits Cetus.

    $ merjune = True

    scene bg_cetusoffice1:
        fit "contain"
#    show test_firefly at firefly_blink
    show firefly_background_example at firefly_blink
    show firefly_midground_example
    show firefly_foreground_example
    with dissolve

    show cetus neutral at cetus_center:
        ypos 60
    with dissolve
    $ config.side_image_tag = "june"
    c mermaid neutral "There's a temple located a short distance away from the city. You can start your search there."

    c "Take my nephew with you. He will know the way."

    y mermaid nervous "Prince Thioran? He, er, doesn't seem to be very fond of me..."

    c "He's not fond of many mers these days."

    c "Still, he is the only one who knows about your involvement with the siren. I'd like it to remain that way."

    c "But I'll warn you to keep our little deal to yourself."

    c "If my nephew learns about your true nature, things will only become more troublesome."

    y "...I understand."

    c "Good."

    y "So...what kind of relic should I be searching for? What does it look like?"

    c "Who's to say? No two relics are the same."

    c "I trust you'll make the most of your judgment."

    #If you didn't break out on first try:
    if failescape > 0:
        c "...However simple it may be."
        y "..."
    #If you broke out first try:
    if failescape == 0:
        c "You're a clever one. I'm sure you will figure it out."

    "How am I meant to find something when I don't even know what it looks like?"

    "...but it's not like I have much of a choice, either."

    c "I'll send Prince Thioran to join you tomorrow. I suggest you get some rest until then."

    "Cetus dismisses me with a wave of his hand."

    y "I will, thank you."

    c "Oh, and [y] Finch? Do try to use the door when you next leave your room."

    c "I'm afraid our windows won't survive another one of your daring escapades."

    y "Ha...haha..."

    "He's not going to let me forget that, is he?"

    #SCENE CHANGE - fade to black

    scene bg black with Dissolve(2.0)
    stop music fadeout 1.0

    "I return to my room to try to get some rest."

    "Sleep doesn't come as easily this time around."

    #play knock sfx
    play sound "audio/sfx_guestDoorKnock.ogg" volume 0.5

    "Just as I start to drift off, a knock at my door wakes me."

    #SCENE CHANGE - CASTLE ROOM

    scene bg palace guestroom:
        fit "contain"
    with dissolve
    $ speaking_char = "Thioran"

    y mermaid shocked "...Just a moment!"

    ny neutral "I swim over to open the door."

    show thioran frown at thioran_center with dissolve

    y mermaid happy "Oh! Good morning, Prince Thioran."

    play music "audio/music/13 Beatiful Reflections.ogg" fadein 1.0 volume 0.8

    p "..."

    ny neutral "The prince looks as though he'd rather be anywhere else."

    y "I'll be in your care today."

    p "...I told you that I'd be keeping an eye on you. If you try to pull any of your tricks today, I'll know."

    y "I won't cause any trouble, I promise you."

    p "Hmph. Follow me."

    #SCENE CHANGE - UNDERWATER WILDERNESS

    scene bg sea:
        fit "contain"
    with fade
    show thioran frown at thioran_center with dissolve
    $ speaking_char = "Thioran"

    ny mermaid nervous "He leads me out of the city, keeping a quick and determined pace."

    "The silence between us is tense and uneasy."

    menu:
        "Is there anything I could say to break the ice?"
        "\"I've never stayed in the capital before.\"":
            y happy "My room is very nice."
            p "You're not visiting for some leisure trip,{i} [y] Finch{/i}. You'd do well to remember that."
            y flustered "Yes, of course. I know..."
            ny nervous "He doesn't have to say my name like it's some kind of curse!"

        "\"Did you sleep well?\"":
            p "..."
            y "Haha...Right, I'm sure you did."
            "I should probably stop talking. He could freeze the ocean over with that glare..."

        "\"...\"":
            "I'd better not. He doesn't really look like he wants to talk."

    "We continue to swim along without a word."

    scene bg sea:
        fit "contain"
    with fade
    show thioran frown at thioran_center with dissolve
    $ speaking_char = "Thioran"

    ny mermaid neutral "Eventually, we arrive at an old building."

    "I don't think anyone has visited this place in a long time."

    y "Thank you for guiding me here."

    p "Save your thanks for the King Regent. I am only here to escort you by his will."

    #(tiny text)
    p "{size=*0.8}...Though I doubt we'll find any trace of the siren this close to the city.{/size}"

    "Traces of the siren? So that's what Cetus told him we're looking for..."

    "I hope I can keep up this act while looking for the relic."

    y "Well, I'm sure Lord Cetus has his reasons!"

    p "..."

    "He pushes the entryway open, and I follow him inside."

    play sound "audio/sfx_heavyDoorClose.ogg" fadeout 2.0 volume 0.5

    #SCENE CHANGE - TEMPLE INTERIOR

    scene bg temple day:
        align (0.5, 1.0)
        pos (0.5, 1.44)
        zoom 0.34
    with dissolve

    window auto hide
    show bg temple day:
        linear 6 pos (0.5, 1.0) zoom 0.34
    with Pause(6.10)

    show bg temple day:
        pos (0.5, 1.0) zoom 0.34

    window auto show

    y mermaid shocked "Oh, wow...How beautiful."
    show thioran frown at thioran_center with dissolve
    $ speaking_char = "Thioran"

    "I wish I could take a picture, but I'd better not take my camera out in front of the prince."

#go up

#    scene bg temple day:
#        align (0.5, 1.0)
#        pos (0.5, 1.0)
#        zoom 0.34
#    with dissolve

#    window auto hide
#    show bg temple day:
#        linear 3 pos (0.5, 1.46) zoom 0.34
#    with Pause(3.10)

#    show bg temple day:
#        pos (0.5, 1.46) zoom 0.34

#    window auto show

    ny mermaid sad "A strange sort of sadness settles over me. {w=0.2}This place must have been rather important once."

    show thioran frown at thioran_center with dissolve
    $ speaking_char = "Thioran"

    p "...Let us get this over with. Don't stray too far."

    y neutral "Right."

    "Let's see...Cetus did tell me the relic could be anything."

label statuepuzzlestart:
    show thioran neutral at thioran_center with dissolve
    menu:
        ny neutral "[ lookaroundtemple ]"
    #After the first choice "Where should I look next?"
################################################################################################################################################################
        "Study the murals.":
            if mural:
                "These murals show the founding story of Maris Lumina."
                #Each of the mural CGs will display for the player to look at
                #Gallery will have all mural CGs under one image and the player can click through them.

                jump statuepuzzlestart

            else:
                $ mural = True
                $ lookaroundtemplenumber += 1
                if lookaroundtemplenumber >= 1:
                    $ lookaroundtemple = "Where should I look next?"

                "Elaborate murals cover the temple walls. It looks like they're telling some kind of story."
                y "I wonder what these could be about?"
                p "Can you not tell? They're meant to depict the founding story of Maris Lumina."
                "Maris Lumina? That's the name of the city isn't it? I remember Cetus mentioning it before."
                "I don't think he mentioned anything about the founding story, though..."

            #(Mural) Choice:
                menu:
                    "What should I do?"
                    #minus thio points
                    "Pretend you know what he's talking about.":
                        $prince_points -=1;
                        y "Oh right. Haha, of course. The founding story."
                        "I quickly glance at the walls."
                        y "The one where the...pink...starfish conquered the blue jellyfish land."
                        p "Enough. This isn't the time for your japery."
                        y nervous "..."
                        p "..."
                        p "Are you acting like this because you truly do not know?"
                        y "I'm sorry. I'm from...really far away. I haven't heard about it before."

                    "Just be honest.":
                        y "I'm sorry, I'm afraid I'm not familiar."
                        p "Enough of that."
                        y nervous "..."
                        p "..."
                        p "...You're serious? You truly do not know?"
                        y "I'm from...really far away. I haven't heard about it before."

                p "Still, how can that be possible?"
                p "Perhaps the encounter with the siren has scrambled your memories."
                p "...Pay attention then. I'll explain it just this once."

                #Show mural CG 1
                p "A very long time ago, before life as we know it today, the sea was shrouded in complete darkness."
                p "It was a time where all were ruled by the Great Ones, ancient beings that could bend reality to their will."
                p "Powerless to stop them, merkind lived bleak and wretched lives."

                #Show mural CG 2
                p "But eventually, their longing and hope for better days gave life to a being named Lumina."
                p "Lumina was made of light itself, the first to ever exist in the world."
                p "She rallied the seas together, to fight against the Great Ones and break away from their rule."

                #Show mural CG 3
                p "Among those who joined her was one named Maris."
                p "She was frail but clever, and once snuck close to the Great Ones to observe them."
                p "It was there she learned the secrets of magic, which she brought back with her to teach to those of her village."

                #Show mural CG 4
                p "Now armed with magic and light, they rose up against the Great Ones and vanquished them once and for all."
                p "But their victory was not without a cost."
                p "Maris had been struck a {color=#f2b950}fatal blow through her chest{/color}, and succumbed to her wounds shortly after."

                #Show mural CG 5
                p "Lumina was then crowned the first king of merkind."
                p "The Students who had learned magic from Maris helped build the city of Maris Lumina as we know it today."

                y "Wow...that's incredible."

                "I had no idea there was a story like that."

                #If Festival Asked is True:
                if askedaboutfestival:
                    p "Yesterday, you had asked if there was a festival coming up."
                    p "I had thought it to be mockery at the time...but yes, it is a festival to celebrate the anniversary of our founding day."
                    y "So that's what it was?"

                #If Festival Asked is False:
                else:
                    p "It'd do you well to remember it this time. The coming festival is a celebration of our founding day."
                    y shocked "I see."

                y veryhappy "Thank you for explaining it to me, Prince Thioran!"

                p "..."

                menu:
                    ny neutral "Still, there's another thing I'm curious about."
                    "Could anyone learn magic like Maris did?":
                        #(+1 Cetus)
                        $ cetus_points += 1
                        p "No. Only those descended from Maris's students can use magic now."
                        p "The King Regent is one of them."
                        y "And Skylla?"
                        show thioran frown with dissolve
                        p "Yes."
                        y "Ah, I see."
                        "It would have been great if I could learn magic to undo the curse myself..."
                        "I guess I'd better make sure I find that relic for Cetus."

                    "Is Lumina your ancestor?":
                        #(+1 Thio)
                        $ prince_points += 1
                        p "Yes. It is the duty of her descendants to be the guiding light of the sea."
                        y "A guiding light...it sounds like you have some big shoes to fill."
                        p "Shoes?"
                        y "Oh! It's, er, a saying from my hometown."
                        y "It just sounds like you've got a lot to live up to."
                        p "..."
                        p "Enough questions. We didn't come here for idle chatter."
                        "Seems that's all I can get out of him for now."

                jump statuepuzzlestart
################################################################################################################################################################
        "Investigate the statue.":
            $ lookaroundtemplenumber += 1
            if lookaroundtemplenumber >= 1:
                $ lookaroundtemple = "Where should I look next?"

        #If murals is False:
            if mural == False:
                "There's a statue of a beautiful mermaid at the end of the temple."

        #If murals is True:
            if (mural == True and muralstatuedialogue == False):
                y "This must be Maris! Is Lumina's statue here too?"
                p "Lumina's statue was built to be in the heart of the city. You won't find it here."
                y "Oh...Is that so?"
                "Come to think of it, I do remember seeing a statue in the city. It was much bigger than this though."
                "I wonder why they weren't placed together. Is it because only Lumina became the king?"
                "...It's a bit sad to see them separated."
                #makes this only play once if player comes back to it
                $ muralstatuedialogue = True

            #(Statue) Choice:

        #If no keystone + no mural:
            if (keystone == False and mural == False and nokeystoneattempt1 == False):
                "Maybe the relic is hidden somewhere on the statue?"
                y "Hello? Miss Statue?"
                "I try knocking on the statue. There's no response from it, but..."
                p "What are you doing?"
                y "Oh, nothing! Just paying my respects."
                p "By trying to break her? Cease that immediately."
                "Okay, so that didn't work. I should go look around some more."
                #makes this only play once if player comes back to it
                $ nokeystoneattempt1 = True
                jump statuepuzzlestart

    #If no keystone + no mural, tried this already:
            if (keystone == False and mural == False and nokeystoneattempt1 == True):
                "I still don't know what to do here. Maybe I should go look around some more."
                jump statuepuzzlestart

    #If no keystone + mural:
            if (keystone == False and mural == True and nokeystoneattempt2 == False):
                if nokeystoneattempt1 == False:
                    "Maybe the relic is hidden somewhere on the statue?"
                "Prince Thioran did say that Maris was struck through the chest."
                "It'd make sense if the relic was hidden in her heart, right?"
                "I pat down the statue."
                "There's no response from it, but..."
                show thioran perturbed with dissolve
                p "What are you doing? Why are you caressing the statue?"
                y "{i}Huh?{/i}" with screenShake
                y "Oh, no, I was just...er..."
                p "..."
                y "..."
                "The prince looks rather perturbed."
                "I must be missing something. I should go look around some more."
                #makes this only play once if player comes back to it
                $ nokeystoneattempt2 = True
                $ caressing = True
                jump statuepuzzlestart

    #If no keystone + mural, tried this already:
            if (keystone == False and mural == True and nokeystoneattempt2 == True):
                p "..."
                "If I keep poking around Maris's statue without a plan, Prince Thioran will probably start getting suspicious."
                "I should keep looking..."
                jump statuepuzzlestart

    #If keystone is True:
            if keystone == True:
                "Maybe I could do something with this flower I found?"
    #(Keystone) Choice:
                menu givemarisflower:
                    "Place the flower on the statue..."

                    "In her eye.":
                        "I hold the flower up and press it against her eye."
                        "..."
                        "It kind of looks like she's wearing an eyepatch."
                        "Maybe I should try something else."
                        jump givemarisflower

                    "In her hand.":
                        "I place it in the palm of her outstretched hand."
                        "Won't you accept this, miss?"
                        "Nothing happens."
                        "Hmm. That's not right."
                        "Maybe I should try something else."
                        jump givemarisflower

    #If murals is True:
                    "In her chest." if mural:
                        if caressing:
                            "I can feel Prince Thioran giving me an odd look. I hope this works this time..."
                        else:
                            "Prince Thioran did say that Maris was struck through the chest."

                        "I carefully place the flower over where her heart would be."
                        jump statuepuzzlefinished

                    "Return":
                        jump statuepuzzlestart

################################################################################################################################################################
        "Examine the plants.":
            $ lookaroundtemplenumber += 1
            if lookaroundtemplenumber >= 1:
                $ lookaroundtemple = "Where should I look next?"

            if lookedatplants:
                "Thalassa flowers are blooming here."
                jump statuepuzzlestart

            "The building itself seems intact but the plants have taken over everything."

            "I swim closer to get a better look."

            "This plant is blooming with dozens of pale blue flowers."

            p "Did you find something?"

            y "I was just looking at the flowers. I haven't seen this kind before."

            p "Thalassa flowers. They used to be harvested here as part of the festival."

            p "Seems they've grown wild in the absence of a caretaker."

            y "Well, they look very beautiful."

            p "Are you done? There are more important things to do than admiring the flowers."
            y "..."

            hide thioran with dissolve
            #(Plants) Choice:
            menu:
                "It couldn't hurt to take one, right?"
                "Pluck a flower from the vines.":
                    #+cetus
                    $cetus_points +=1;
                    "I discreetly pick a flower."
                    "It looks rather elegant. It seems like the kind of thing Cetus might like."
                    $ keystone = True
                    $ lookedatplants = True
                    jump statuepuzzlestart

                "Pick a fallen flower from the ground.":
                    #+thio
                    $prince_points +=1;
                    "I discreetly pick up a flower off the ground."
                    "The blue coloring reminds me of the prince."
                    "...though I should keep that to myself."
                    $ keystone = True
                    $ lookedatplants = True
                    jump statuepuzzlestart

    #When June finishes the puzzle:
label statuepuzzlefinished:
    y "..."

    "The flower starts glowing, emitting a soft light."

    y "Oh!"

    show thioran angry with dissolve
    p "What are you doing? Let go of that!"

    "The prince quickly pulls my hand away from the statue."

    "When the light fades, a small object floats down into my hand."

    show black:
        alpha 0.5
    show hairpin:
        zoom 0.2
        xalign 0.5
        ypos 156
    with dissolve

    "It feels warm to the touch."

    "Is this the relic Cetus was talking about?"

    "It looks a bit like the hairpin I used to escape my room."

    hide black
    hide hairpin
    show thioran neutral
    with dissolve

    p "...It seems to have chosen you."

    p "Nevermind that. What were you thinking?"

    p "You cannot be so reckless when you see magic. That could have gone very differently."

    y sad "Oh, I'm sorry. I didn't think it'd be dangerous."

    y shocked "You're not hurt, are you?"

    "Prince Thioran lets out a long sigh."

    p "We will bring this to Lord Cetus immediately."

    p "Whether this relic is related to the siren or not, it will be safest in his hands."

    y veryhappy "Yes! Let's do that."

    ny happy "And then I can fulfill my end of the deal!"

    ny neutral "As we head out, I can't help but admire the temple one more time."

    "I hope this place will have more visitors again someday."

    scene bg sea:
        fit "contain"
    with fade
    show thioran frown at thioran_center with dissolve
    $ speaking_char = "Thioran"

    y mermaid happy "I'm glad we came here! It kind of feels like we found buried treasure."

    p "You'd do well to be more cautious. There's no telling what this relic is capable of."

    y neutral "Ah, well, I suppose that's true."

    #sfx seastormrumble

    y "Huh? Do you feel that?"

    "The currents are starting to pick up."

    p "The storm is approaching."

    y "We'd better head back quickly."

    #sfx magic boom
    "A rumble echoes ominously through the water."

    p "Wait."

    show thioran frown:
        subpixel True pos (0.3, 1.36) zoom 1.32

    with dissolve

    "The prince puts his arm out in front of me."

    p "There's someone else here."

    "Following his gaze, I see a familiar figure lurking in the distance."

    hide thioran
    show skylla
    with dissolve

    y shocked "That's...that's her! That's the siren!"

    hide skylla
    show thioran
    show thioran angry:
        subpixel True pos (0.3, 1.36) zoom 1.32

    with dissolve

    p "{i}Skylla.{/i}"

    show thioran frown with dissolve
    p "To think she'd show herself so close to the city."

    y "What do we do?"

    "How did she find us?"

    "Did she come here...for me?"

    "For a moment, it seems as though Prince Thioran is going to charge straight at her."

    "But then he hesitates, looking back at me."

    p "...Steady yourself. It's possible she was drawn to the relic you found."

    p "On my signal, turn away and swim as fast as you can."

    p "We will be safe once we make it to the city."

    y "Right...okay. Got it."

    #Show blurry bg and sand overlay?
    show bg sea:
        subpixel True additive 0.0 blur 10.01 matrixcolor InvertMatrix(0.0)*ContrastMatrix(1.0)*SaturationMatrix(1.0)*BrightnessMatrix(0.0)*HueMatrix(0.0)

    "A strong current kicks up a cloud of sand."

    p "Now!"

    "Prince Thioran grabs my hand, and we start swimming."

    "Is the siren chasing us? I can barely see ahead."

    #sfx siren humming
    "Somewhere behind us, I hear her humming."

    "Then..."

    "An explosion of magic shakes the water." with screenShake

    p "!"

    "The prince suddenly pushes me away as heavy debris comes rushing towards us."

    #SCENE CHANGE - WHITE SCREEN
    scene bg white with dissolve

    y mermaid shocked "Prince Thioran!"

    scene bg sea:
        fit "contain"
        subpixel True additive 0.0 blur 10.01 matrixcolor InvertMatrix(0.0)*ContrastMatrix(1.0)*SaturationMatrix(1.0)*BrightnessMatrix(0.0)*HueMatrix(0.0)
    show thioran frown at thioran_center
    with Dissolve (2.5)

    "When the dust settles, I see Prince Thioran trapped under the rubble."

    p "Go! The city is just ahead!"

    y mermaid shocked "What? I'm not leaving without you!"

    menu savetheprince:
        "Save the prince!"
        "Pull him out!":
            #fucked up saving him = true
            $saveprincefail = True
            "..." with hpunch
            "It's no use. He's trapped."
            #Sfx seastormrumble
            "The storm feels like it's getting more intense!"
            p "What are you doing? Get out of here!"
            jump savetheprince
        "Push off the debris!":
            "The debris is pinning him down. He can't get out like this!"
            "With all my might, I try to lift the rubble off of him."
            pass

    y "It's heavy!"

    p "Don't be foolish!"

    if prince_points >= cetus_points:
        "But I'm not giving up. There's no way I'll leave him behind with Skylla!"

    if cetus_points > prince_points:
        "But I'm not giving up. There's no way I can go back to Lord Cetus without him."

    "One last push!"

    y "Arghh!!!" with screenShake

    "Prince Thioran finally breaks free."

    show thioran shocked with dissolve
    p "You..."

    y "It worked! Come on, let's get out of here!"

    "I hoist his arm over my shoulder, and we swim on through the storm."

    "My heart feels like it's beating out of my chest."

    hide thioran with dissolve

    #SCENE CHANGE - MARIS LUMINA

    scene bg_marislumina day:
        fit "contain"
    show thioran frown at thioran_center
    with fade
    play music bgm_capital volume 0.8

    "Finally, the sounds of the storm fade away."

    y mermaid "We made it!"

    p "..."

    y "Are you alright, Prince Thioran?"

    p "You...could have gone ahead."

    menu:
        "I could have.":
            y "But I didn't want to leave you behind."

        "I couldn't just leave you behind.":
            #+thio points
            $prince_points +=1;
            y "I know you were trying to keep me safe too."

    p "I...ugh."

    "Whatever else he was trying to say gets cut off by a grimace of pain."

    y "Let's hurry back to the castle! We should get someone to treat your wounds."

    p "Wait. I can't be seen like this."

    p "Take me through the back entrance."

    y "What? But won't that take longer?"

    p "Please."

    y mermaid shocked "..."

    y neutral "I understand. Hang tight, okay?"

    "Following his directions, we eventually make it back to the castle."

    scene bg palace hallway:
        fit "contain"
    show thioran frown at thioran_center
    with fade
    play music bgm_capital volume 0.8

    ny mermaid neutral "Soon after we arrive, we come across a familiar figure."

    show cetus neutral at cetus_left:
        ypos 60

    show thioran at thioran_right:
        xzoom -1
    with dissolve

    y "Ah! Lord Cetus!"

    c "There you are. I was about to send guards out to search for the two of you."

    show cetus displeased with dissolve
    "He pauses after noticing the prince."

    c "What happened?"

    p "The siren. She found us on our way back."

    show cetus shocked with dissolve
    c "{i}What?{/i} To come this close to the city...she's getting bolder."

    show cetus displeased with dissolve
    c "No, never mind that. We must get you treated first."

    "Cetus takes Prince Thioran from me."

    y "Will he be okay? Is there anything else I can do?"

    c "Not unless you've become a healer since last we spoke."

    c "Wait for me in my office, [y] Finch."

    p "I just...need a moment to rest. I don't need to see a healer."

    c "This isn't the time to be stubborn, nephew."

    hide thioran
    hide cetus
    with dissolve

    "Their voices fade away as they swim off."

    "..."

    "I hope he'll be alright."

    scene black with dissolve
    if prince_points >=3:
        "I feel the absence of the prince's warmth as I make my way over to Cetus's office."

    else:
        "I feel the absence of the prince's weight as I make my way over to Cetus's office."


    scene bg_cetusoffice1:
        fit "contain"
#    show test_firefly at firefly_blink
    show firefly_background_example at firefly_blink
    show firefly_midground_example
    show firefly_foreground_example
    with dissolve

    "..."

    "After some time, Cetus returns."

    show cetus at cetus_center:
        ypos 60
    with dissolve

    y mermaid neutral "Lord Cetus! How is he?"

    c "It seems luck was on his side today. He will be fine after some rest."

    y "Really? Oh thank goodness..."

    "That rubble that landed on him was so heavy. I'm glad it wasn't worse."

    c "Now, I would hear of what happened."

    "Cetus takes a seat at his desk."

    c "All of it. Do not leave anything out."

    "I explain how everything started on our journey back to the city."

    y "Prince Thioran got caught under the rubble the siren summoned."

    y "He was injured because he was trying to protect me."

    "Cetus lets out a long sigh."

    c "I should have known."

    c "That foolish boy. Too softhearted for his own good."

    y sad "..."

    #If player picked wrong choice first for freeing Thio:
    if saveprincefail == True:
        c "Still, I suppose I should be satisfied that the two of you came back alive."
        c "The relic will have to wait until the storm has settled."

    #If player picked right choice for freeing Thio: (+cetus)
    else:
        $cetus_points += 1;
        c "Still, you did well by bringing him back in one piece."
        c "Rest for now, [y] Finch. The relic can wait until the storm has settled."

    y neutral "Ah, wait! We did find something at the temple."

    "I take the hairpin out of my purse and hand it over to Cetus."

    y "Is this the relic you were talking about? It was hidden in Maris's statue."

    "Cetus turns the hairpin over in his hands, carefully examining it."

    c "There's no mistaking the magic coming from this."

    y shocked "...!"

    c "But to think that the temple's relic would take the form of a simple pen."

    y happy "Yes, a-"

    y shocked "Huh? A pen?"

    c "A pen. Surely you're familiar?"

    y flustered "We have them! I just haven't seen an underwater pen before."

    "Come to think of it, the 'hairpin' I used to escape my room yesterday was next to a letter...That must have been a pen as well."

    y shocked "If it's a relic, then...what does it do?"

    c "A question for the ages."

    "Cetus hands me the relic..."

    "Then he takes out a scroll, unfurling it on his desk."

    c "Why don't you give it a try?"


    menu:
        y nervous "But..."
        "Wouldn't you rather handle it yourself?":
            #+cetus
            $ cetus_points += 1;
            c "The relic chose you, didn't it? The honor is yours."
            y "Well, if you're sure..."
            y "I haven't written like this before, but I'll do my best."

        "Is that safe?":
            #+thioran
            $ prince_points +=1;
            y "The magic won't hurt me, will it?"
            c "I suppose we're about to find out."
            y "..."

    "The end is sharp, and doesn't seem to use ink. I'll just try scratching the paper, then...?"

    "I start writing my name, but the pen glides as if it has a mind of its own, taking my hand with it."

    y shocked "...!"

    "An intricate web of glowing lines appear above the scroll."

    y "It's...drawing something."

    "When the pen finally stops, a completed drawing is floating in front of me."

    #show drawing 1

    c "A scrollmaker's wheel. Likely the very one that created this scroll."

    "So this is how mermaids make paper."

    "I wonder..."

    "I still have the other pen in my bag."

    "..."

    "Let's see..."

    c "Fascinating."

    #show drawing 2

    "It's a...mermaid."

    "She appears to be writing something."

    "I wonder if she was the previous owner of the pen?"

    if letter == True:
        "She must have been the one who wrote that letter. I can't tell if Cetus recognizes her or not..."

    c "This relic seems to draw an object's history."

    y "It's a memory of the past, just like a photograph."
    
    "I wonder how this relic came to be in the temple? It must have been hidden there for a reason."

    "..."

    "More importantly..."

    menu:
        "Now that you have this relic, can I go home?":
            c "YForgotten our deal already, have you? It'll take more than one relic to stop the siren."
            y "Right..."
            "I thought as much...well, it was worth a shot!"

        "Where should I look for the next relic?":
            #+cetus
            $ cetus_points += 1;
            c "I can commend your enthusiasm, but there's no sense in having you swept away by the storm before it's settled."
            y "...You're right."
            "Can't he at least give me a hint?"

c "Hold onto it closely for now."

y "But don't you need it?"

c "Eventually, yes. Until then, you may find it useful for locating other relics."

y "..."

"Does this mean I've earned his trust? Or am I somehow still being tested?"

"I hope I don't lose it somehow..."

c "Relics have a way of finding their way back to their owners. Not even the siren herself could pry it from your hands."

"Cetus must've read the look on my face."

y "I see."

c "Return to your room for the night. We shall continue this discussion after the storm has passed."

y "Yes, I am rather tired. Good night, Lord Cetus."


#SCENE CHANGE - BLACK SCREEN
scene bg black with Dissolve(2.0)

"It feels like a lot happened today..."

"I found the pen relic, and it seems pretty useful, but Cetus still needs more."

"With Prince Thioran injured, will I need to search for the next one by myself? I hope not."

"For now, I can only wonder what tomorrow will bring."

jump endofdemo
