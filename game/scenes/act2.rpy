################################################################################
## Twice-Told Tale - Act 2: The Warm Table  (scenes 2.1-2.17)
################################################################################
label act2_2_1:
    # DAY 9 · SCENE 2.1 · The Margin Door
    scene bg corridor_mist
    with act_wipe
    $ set_page(21, 9)
    $ show_act("II", _("The Warm Table"))
    $ show_title(_("DAY 9 · SCENE 2.1\nThe Margin Door"))
    play music audio.page_walk fadein 2.0  # “Page-Walk”: a harp, glass chimes, very far away.
    show echo cold at at_left
    show wanderer guarded at at_right
    with soft_dissolve
    nahida "(voice only, from the other side) You can look. You cannot change what happened."
    mc "And if we try?"
    nahida "The memory will not change. You might."
    nahida "If the ink cracks, stop. It means someone is being hurt. I cannot always tell who."
    scene bg shakkei_pavilion
    with slide_left
    n "Ahead, a wooden veranda emerges from the mist. A hidden mansion, half swallowed by moss and ferns. A single lantern burns inside."
    show echo cold at at_left
    with soft_dissolve
    echo "I know this place."
    mc "You do?"
    echo "I know the ceiling. I counted the cracks."
    mc "How many?"
    echo "Three hundred and eleven."
    echo "I had time."
    show wanderer guarded at at_right
    with soft_dissolve
    n "The Wanderer stops at the last step of the veranda. He does not cross the threshold. His hand rests on the doorframe, white-knuckled."
    wanderer "I’ll wait here."
    echo "You always do."
    wanderer "I came in this far."
    echo "You’re standing on the step."
    n "The Wanderer looks down, as if the step has personally betrayed him."
    hide echo
    with soft_dissolve
    n "The Echo walks in. You follow."

label act2_2_2:
    # SCENE 2.2 · The Sleeping Room
    $ show_title(_("SCENE 2.2\nThe Sleeping Room"))
    scene bg tatami_room
    with slide_left
    $ show_cg_achievement("sleeping_puppet")
    scene cg sleeping_puppet
    with iris_open
    play music audio.slumber fadein 2.0  # “Slumber”: solo shamisen, then silence.
    echo "(very quiet) Hm. They made me smaller than I remember."
    n "Footsteps. The screens slide open. Two women enter. One in purple and silver, her expression a grief held very still. The other in white and red, ears forward, a small curve to her mouth."
    $ show_cg_achievement("raiden_yae")
    scene cg raiden_yae
    with scene_fade
    pause
    miko "Here it is. The prototype."
    scene bg tatami_room
    with soft_dissolve
    show ei sad at at_left
    show yae amused at at_right
    with soft_dissolve
    ei "He is weeping."
    miko "Puppets don’t weep."
    ei "This one does. In his sleep."
    miko "Then someone built him wrong."
    ei "That is not his fault."
    miko "No. But it will be his problem if you leave him here."
    n "Ei kneels. Her hand hovers over the puppet’s face and does not touch it."
    ei "He is not ready for a Gnosis."
    show ei serious at at_left
    ei "I will not destroy him."
    miko "That was the easy part of the decision. What comes after?"
    ei "I will seal his power. He can wake when he wishes and live as he likes."
    miko "In a pavilion no one visits."
    ei "I know."
    miko "And if he never wakes?"
    show ei soft at at_left
    ei "(a long breath) Then he will have rest."
    n "She takes a small gold feather from her sleeve and presses it into the sleeper’s hand. His fingers curl around it without waking."
    ei "So that he may know whose he was, if he ever needs to."
    show yae smug at at_right
    miko "Or so that he knows who left him."
    ei "..." 
    ei "I hope he never has to wonder."
    hide ei
    hide yae
    with soft_dissolve
    play sound audio.sfx_page
    n "The ink on the floor splits: a hairline crack running toward the Echo’s feet."
    show echo cold at at_left
    with soft_dissolve
    echo "Pity."
    echo "She looked at me and decided I was too soft to be useful."
    echo "Then she called leaving me here kindness."
    show echo grieving
    with quick_dissolve
    n "He rubs his thumb along the seam of his sleeve. Once. Twice. He stops when he notices you looking."

    # CHOICE: The crack is spreading. He is looking at you.
    menu:
        "“It looks like love. A clumsy one.”":
            $ _sel_1 = "A"
            $ bump('m', 1)
        "“It looks like she didn’t know how to hold you.”":
            $ _sel_1 = "B"
            $ bump('b', 1)
        "“What do you think it was?”":
            $ _sel_1 = "C"
            $ bump('m', 1)
            $ bump('b', 1)

    if _sel_1 == 'A':
        show echo cold
        with quick_dissolve
        echo "(sharply) She left me in a closet."
        mc "I know."
        echo "Then don’t call it love."
        mc "I didn’t say it was enough."
    elif _sel_1 == 'B':
        echo "Hold. Yes. She never learned how."
        echo "Neither did I, I suppose."
    elif _sel_1 == 'C':
        echo "(after a long silence) I don’t know."
        mc "That’s all right."
        echo "No, it isn’t. But it’s what I’ve got."

label act2_2_3:
    # DAY 10 · SCENE 2.3 · The Threshold
    $ set_page(20, 10)
    $ show_title(_("DAY 10 · SCENE 2.3\nThe Threshold"))
    scene bg veranda
    with scene_fade
    play music audio.what_he_kept fadein 2.0  # “What He Kept”: low strings.
    show wanderer tired at at_center
    with soft_dissolve
    wanderer "You didn’t need to see that."
    mc "Neither did you."
    wanderer "I saw it once before. In a capsule Nahida kept."
    wanderer "I watched the whole thing. Then I watched it again, because apparently once wasn’t enough."
    mc "Did it help?"
    wanderer "No."
    n "He rubs at a spot on the doorframe where the varnish has worn away."
    wanderer "It made me angrier. Then it made me feel stupid for being angry. Neither was fair to him."
    n "He finally steps inside, one pace, and then stops."
    wanderer "That’s all I can manage today. Tell him that."

label act2_2_4:
    # DAY 11 · SCENE 2.4 · The Archive Annex · Night
    $ set_page(19, 11)
    $ show_title(_("DAY 11 · SCENE 2.4\nThe Archive Annex · Night"))
    scene bg annex_night
    with scene_fade
    play music audio.three_hundred_and_eleven fadein 2.0  # “Three Hundred and Eleven”: a music box, played badly on purpose.
    show echo grieving at at_center
    with soft_dissolve
    echo "I woke up."
    echo "No one came in. No one said my name. So I counted the cracks in the ceiling."
    mc "All of them?"
    echo "Three hundred and eleven."
    echo "I counted them again when I forgot the number. Then I started over."
    show echo cold
    with quick_dissolve
    echo "Don’t make that face. I’m not asking you to feel sorry for me."

    # CHOICE: You are sitting nearby. He has not looked at you.
    menu:
        "Sit down beside him and say nothing.":
            $ _sel_2 = "A"
            $ bump('m', 1)
        "Pour him a cup of tea, no sugar.":
            $ _sel_2 = "B"
            $ bump('w', 1)
        "“You woke up on your own. That counts.”":
            $ _sel_2 = "C"
            $ bump('b', 1)

    if _sel_2 == 'A':
        echo "Don’t pity me."
        mc "I’m not."
        echo "You’re very quiet for someone who isn’t."
        mc "I’m trying not to make this about me."
    elif _sel_2 == 'B':
        show echo sneer
        with quick_dissolve
        echo "(takes it, sniffs) You made it too strong."
        mc "I followed the instructions."
        echo "Then the instructions are wrong."
    elif _sel_2 == 'C':
        show echo smile
        with quick_dissolve
        echo "(a very small laugh) It counts. It does. I’d like it to count more."

    # END OF PAGE-WALK ONE

    # A quiet return to the present before the next memory.
    scene bg annex_night
    with scene_fade
    $ show_title(_("INTERLUDE · What the Memory Leaves Behind"))
    play music audio.the_table fadein 1.5
    show echo cold at at_left
    show wanderer tired at at_right
    with soft_dissolve

    n "When the page releases you, the room seems too ordinary to be trusted. A lamp. A table. Rain tapping the high windows. The Echo has both hands around his cup, though the tea has gone cold."

    mc "You remembered the ceiling before you remembered anything else."
    echo "It was there. It didn't ask questions."
    wanderer "I could have come back."
    echo "Yes."
    wanderer "I kept thinking I’d do it when I knew what to say."
    echo "And did you ever find out?"
    wanderer "No."
    echo "Then you could have come back and said nothing."

    n "The Wanderer looks toward the window. His shoulders shift as if he is about to stand. He stays where he is. The Echo notices; he pretends not to."

    menu:
        "Ask what the memory got wrong.":
            $ bump("m", 1)
            mc "What did the memory leave out?"
            echo "The waiting. I used to hear footsteps in the corridor and sit up so fast I made myself dizzy."
            wanderer "I came back once."
            show echo startled
            with quick_dissolve
            echo "What?"
            wanderer "I stood outside the door. I heard you counting."
            show echo cold
            with quick_dissolve
            echo "And you left."
            wanderer "Yes."
            echo "You could have knocked."
            wanderer "I know."
            n "The Wanderer starts to answer again. The Echo lifts one hand, and this time he stops."
        "Ask the Wanderer to stay until the tea is cold.":
            $ bump("w", 1)
            mc "No more explanations tonight. Stay until the tea is cold."
            wanderer "It’s already cold."
            mc "Then you’ve got no excuse to leave early."
            show echo amused
            with quick_dissolve
            echo "She’s learning."
            n "The Wanderer sits. The Echo keeps his eyes on his cup, but his shoulders ease a fraction."
        "Ask the Echo whether he wants the next memory now.":
            $ bump("b", 1)
            mc "We can stop before the next door."
            echo "I know."
            mc "That wasn't an answer."
            echo "No. I want to see it. I just don't want him to call my wanting it permission to leave me alone in it."
            wanderer "I won't."
            echo "You don't get to promise that on my behalf."
            show wanderer soft
            with quick_dissolve
            wanderer "Then I promise I'll ask."

    n "The Folio lies open between you. Its next page smells faintly of iron and salt. Nobody reaches for it until the rain changes direction."

    n "Tatarasuna is waiting on the other side."
    $ set_page(18, 12)
    scene bg green_corridor
    with slide_left
    $ show_title(_("DAY 12 · INTERLUDE\nThe Akademiya Corridor"))
    play music audio.rumors fadein 2.0  # “Rumors”: a clarinet, thin and wary.
    n "Two students whisper at a window."
    student "...a Fatui doctor. Asking about old Irminsul records. Nobody’s seen his face."
    show wanderer guarded at at_right
    with soft_dissolve
    n "The Wanderer stops. His cup taps the sill once; he sets it down before it can slip."
    wanderer "Did they say what he wanted?"
    student "No. Just asked for records."
    wanderer "Then stop repeating it in the corridor."
    hide wanderer
    with soft_dissolve
    n "He walks on before the student can answer. He has not looked at either of you."

label act2_2_5:
    # DAY 13 · SCENE 2.5 · The Margin Door, Second Page
    $ set_page(17, 13)
    $ show_title(_("DAY 13 · SCENE 2.5\nThe Margin Door, Second Page"))
    scene bg cinders_path
    with door_blinds
    play music audio.tatarasuna fadein 2.0  # “Tatarasuna”: low taiko pulse, a hammer keeping time.
    show echo cold at at_left
    with soft_dissolve
    nahida "(voice only) This is the second room."
    show wanderer guarded at at_right
    with soft_dissolve
    n "Behind you, the Wanderer takes one step across the doorway. Then a second. Then stops."
    wanderer "I’ll go as far as I can."
    echo "(without turning) You can stop when you need to."
    wanderer "I know."
    echo "I’m saying it so you don’t have to pretend you’re fine."
    scene bg mikage_furnace
    with scene_fade

label act2_2_6:
    # SCENE 2.6 · The Forge
    $ show_title(_("SCENE 2.6\nThe Forge"))
    n "A man with a tied-back topknot and a worn yoriki’s coat leads a barefoot puppet into the yard. A red feather is stitched into his collar."
    katsuragi "Found him wandering by the shore. No name, no people. Poor thing doesn’t even know where he’s from."
    n "His smile stays in place until the workers turn away."
    katsuragi "(low) Keep that gold feather hidden. And don’t tell anyone where you came from."
    puppet "(quietly) Why?"
    katsuragi "Because I’m asking you to."
    puppet "That isn’t a reason."
    katsuragi "No. It isn’t."
    n "The puppet nods. He does not understand. He holds the feather close to his chest."
    # [CG: The gold feather turning in the Echo's fingers.]
    $ show_cg_achievement("gold_feather")
    show cg gold_feather with soft_dissolve
    pause
    hide cg with soft_dissolve

    worker "A wandering eccentric, is he? A kabukimono."
    worker2 "Look at the hat. Look at the feet."
    n "A broad-shouldered smith with a scarred forearm shoves a hammer into the puppet’s hands."
    niwa "Hold it like a bird, kid. Not too tight, not too loose. You’re holding it like you want to kill the handle."
    show echo grieving at at_left
    with soft_dissolve
    echo "(watching, very quiet) Niwa."
    mc "You knew him."
    show echo smile
    with quick_dissolve
    echo "He was the loudest man in the yard. He taught me to hold a hammer, then complained about how I held it. When I got it right, he complained louder."
    mc "That sounds like praise."
    echo "It was. I think."
    echo "He always made sure I had lunch before he started shouting again."
    play sound audio.sfx_hammer
    with shake

label act2_2_7:
    # SCENE 2.7 · The Night of the Blade
    $ show_title(_("SCENE 2.7\nThe Night of the Blade"))
    scene bg furnace_yard_night
    with scene_fade
    play music audio.sword_dance fadein 2.0  # “Sword Dance”: shamisen and drum, joyous and a little reckless.
    $ show_cg_achievement("sword_dance")
    scene cg sword_dance
    with scene_fade
    niwa "(shouting over the music) Kabukimono! Show them how a wanderer dances!"
    n "Beside you, the Echo’s foot is tapping the beat. He has not noticed."

    # CHOICE: His foot is keeping time.
    menu:
        "“You can dance with the memory. Nobody’s watching.”":
            $ _sel_3 = "A"
            $ bump('b', 1)
        "“You look happy in there.”":
            $ _sel_3 = "B"
            $ bump('m', 1)
        "Say nothing. Tap your own foot along with his.":
            $ _sel_3 = "C"
            $ bump('w', 1)

    scene bg furnace_yard_night
    with soft_dissolve

    if _sel_3 == 'A':
        show echo shy at at_center
        with soft_dissolve
        echo "(stops, then, deliberately, starts again) I was bad at it. He told me I was good."
        mc "Both of those can be true."
    elif _sel_3 == 'B':
        show echo smile at at_center
        with soft_dissolve
        echo "I was. (He laughs, then doesn’t.) That’s the problem with it."
    elif _sel_3 == 'C':
        show echo shy at at_center
        with soft_dissolve
        n "He notices. He looks at your foot. He looks away. His own does not stop."

label act2_2_8:
    # SCENE 2.8 · A Visitor with a Kind Face
    $ show_title(_("SCENE 2.8\nA Visitor with a Kind Face"))
    scene bg furnace_morning
    with scene_fade
    play music audio.escher fadein 2.0  # “Escher”: a clean, polite piano motif with something wrong underneath.
    escher "A little crystal marrow in the charge. You’ll find the steel runs hotter, cleaner, faster. Think how many more blades you could make."
    niwa "(arms crossed) It’s a lot of promises for one lump of rock."
    escher "Skepticism is healthy. Try it first. I’ll stay as long as you like."
    show echo cold at at_left
    show wanderer hurt at at_right
    with soft_dissolve
    n "The Wanderer, two paces inside the door, goes gray."
    wanderer "That’s him."
    echo "Who?"
    wanderer "Look at his hands. Watch how he takes notes."
    n "Escher smiles at a worker. The smile is the exact shape of a man examining a specimen."
    play sound audio.sfx_roar
    with jolt

label act2_2_9:
    # DAY 14 · SCENE 2.9 · The Plague of Tatarasuna
    $ set_page(16, 14)
    $ show_title(_("DAY 14 · SCENE 2.9\nThe Plague of Tatarasuna"))
    scene bg sickward
    with scene_fade
    play music audio.smoke fadein 2.0  # “Smoke”: a single bowed string, distorted.
    n "The crystal marrow is the remains of a serpent. It was never going to burn clean."
    n "The puppet runs along the cots, bare feet gone black with soot. He is carrying a bundle of wet cloth."
    show echo grieving at at_center
    with soft_dissolve
    echo "I went to the shrine. They told me someone there would help."
    scene bg shrine_night
    with scene_fade
    show yae neutral at at_center
    with soft_dissolve
    miko "The Shogun is not receiving anyone. She has sealed herself away."
    puppet "(very small) They are dying. Please."
    miko "(a long pause) I’ll send help. Immediately."
    puppet "You are lying."
    show yae smug at at_center
    miko "I never lie about help. I only lie about how long it takes."
    hide yae
    with soft_dissolve
    show echo sneer at at_far_left_crowd
    with soft_dissolve
    n "The Echo, watching, makes a tiny sound that is nearly a laugh."
    echo "She said ‘immediately.’ I waited all night."
    mc "Did help come?"
    show echo grieving
    with quick_dissolve
    echo "Not that night."

label act2_2_10:
    # DAY 15 · SCENE 2.10 · The Page as He Remembers It
    $ set_page(15, 15)
    $ show_title(_("DAY 15 · SCENE 2.10\nThe Page as He Remembers It"))
    scene bg furnace_yard_warped
    with soft_wipe
    play music audio.what_i_remember fadein 2.0  # “What I Remember”: the Escher motif, played slowly and wrongly.
    escher "Niwa left last night. Took his family and went."
    puppet "No."
    escher "I know you trusted him."
    puppet "He said he would come back."
    escher "People say a great many things when they want to comfort someone."
    n "A wooden box is pressed into the puppet’s hands."
    escher "The furnace needs purging. Take this to the heart of it. You’re the only one who can survive it."
    $ show_cg_achievement("puppet_furnace")
    scene cg puppet_furnace
    with iris_open
    play sound audio.sfx_roar
    with quake
    n "He comes out. He is alive. The box is open. Inside lies a small, withered, human heart."
    escher "(softly) From a man Niwa killed. For you. He knew what you wanted."
    n "The puppet drops the box. He throws the heart as far as he can. Then he runs."
    scene bg furnace_yard_warped
    show echo cold at at_center
    with soft_dissolve
    echo "(flat) That’s the second one. That is what Niwa did to me."
    echo "I have thought about it for five hundred years. He left. He left me a heart in a box and he left."

label act2_2_11:
    # DAY 16 · SCENE 2.11 · The Truth Page
    $ set_page(14, 16)
    $ show_title(_("DAY 16 · SCENE 2.11\nThe Truth Page"))
    play music audio.what_was_written fadein 2.0  # “What Was Written”: solo cello, bare.
    n "The red fades. The ink on the page turns white, then silver. The warping stops. Everything is suddenly, painfully clear."
    scene bg furnace_room
    with scene_fade
    niwa "(to himself) If I go into the heart of it, I can hold it steady. Long enough. Just long enough."
    n "He sets his hand against the device. A second shadow falls across the floor. Escher, in the doorway, glasses catching the light."
    escher "That is a very generous plan, Niwa. Unfortunately I need your heart more than your courage."
    n "The light goes out of the room."
    # The camera pulls back before anything is shown.
    play sound audio.sfx_roar
    with quake
    n "Later. Niwa’s workbench, the hammer still on it. A scrap of paper under the hammer."
    $ show_cg_achievement("niwa_note")
    scene cg niwa_note
    with iris_open
    echo "..."
    n "The Echo doesn’t move. He doesn’t speak. The ink at his feet begins to crack."
    echo "He did not leave."
    echo "He did not leave."
    scene bg furnace_room
    show echo grieving at at_left
    with soft_dissolve
    echo "I spent five centuries hating a man who was going to give his life and I... I hated him. I hated his family. I broke his bloodline’s school with my own hands."
    show echo startled
    with quick_dissolve
    n "He turns on the Folio. His hand shoots toward the open page, not to touch it. To tear it out."
    echo "Take it back. Strike it. Strike the whole name. If it’s me, if it’s all me, then take me out of it—"
    n "The ink around him splits with a sound like a bell cracking."

    # CHOICE: He is reaching for the page. Move.
    menu:
        "Catch his wrist with both hands. No Pen.":
            $ _sel_4 = "A"
            $ bump('m', 1)
            $ bump('b', 1)
        "Use the Pen to hold the page still.":
            $ _sel_4 = "B"
            $ bump('pen', 1)
            $ bump('m', -1)
        "Step back and let the Wanderer speak.":
            $ _sel_4 = "C"
            $ bump('w', 1)
            $ bump('m', 1)

    if _sel_4 == 'A':
        show echo grieving
        with quick_dissolve
        echo "(shaking) Let go."
        mc "No."
        echo "Quill—"
        mc "I said no."
    elif _sel_4 == 'B':
        n "The page locks. The Echo freezes, his hand a finger-width from it. Deeper in the Folio, another page curls and burns."
        $ set_page(pages_left - 1)
        show echo cold
        with quick_dissolve
        echo "(slowly) You held me still."
        echo "You held me still."
    elif _sel_4 == 'C':
        n "You step back. The Wanderer crosses the threshold completely, for the first time."

    # In all three cases, the Wanderer arrives in the next beat.
    show echo grieving at at_left
    show wanderer hurt at at_right
    with soft_dissolve
    wanderer "I did that."
    wanderer "I reached for the page and I tore myself out of it. I thought I’d fix it. The world just wrote itself again, the same, without me. Every person I’d hurt was still hurt. Niwa was still dead."
    wanderer "The only thing that changed was that I had to come back and live with it. Alone. With no one who knew my name."
    echo "(hoarse) Then what was any of it for?"
    wanderer "I don’t know. I’m still looking for that. But I can tell you the answer isn’t going away."
    play music audio.warm_table fadein 3.0
    n "The Echo’s knees go. The Wanderer goes down with him, one hand still around his arm. The ink beneath them steadies."

label act2_2_12:
    # DAY 17 · SCENE 2.12 · The Archive Annex · Dawn
    $ set_page(13, 17)
    $ show_title(_("DAY 17 · SCENE 2.12\nThe Archive Annex · Dawn"))
    scene bg annex_dawn
    with scene_fade
    play music audio.quiet fadein 2.0  # “Quiet”: almost silence, a faint wind.
    show echo grieving at at_left
    show wanderer tired at at_right
    with soft_dissolve
    echo "There’s a third door."
    wanderer "There is."
    echo "I don’t want to open it."
    wanderer "I know."

    # CHOICE: He has asked a question without asking it.
    menu:
        "“We can wait. A page can wait.”":
            $ _sel_5 = "A"
            $ bump('w', 1)
        "“We go together. Same day. All three of us.”":
            $ _sel_5 = "B"
            $ bump('m', 1)
        "“Your decision. We’ll follow.”":
            $ _sel_5 = "C"
            $ bump('b', 1)

    if _sel_5 == 'A':
        echo "One day. Only one."
        wanderer "Fine."
    elif _sel_5 == 'B':
        echo "(a long exhale) Together. Fine. Together."
    elif _sel_5 == 'C':
        show echo startled
        with quick_dissolve
        echo "(startled) ...You’d follow me."
        mc "Into a furnace, apparently."

    # END OF PAGE-WALK TWO

label act2_2_13:
    # DAY 18 · SCENE 2.13 · The Margin Door, Third Page
    $ set_page(12, 18)
    $ show_title(_("DAY 18 · SCENE 2.13\nThe Margin Door, Third Page"))
    scene bg corridor_mist_snow
    with door_blinds
    play music audio.the_boy fadein 2.0  # “The Boy”: a lullaby on a thin flute, almost too slow to follow.
    show echo cold at at_left
    with soft_dissolve
    nahida "(voice only) The third room is the smallest. I’m sorry for that."
    show wanderer soft at at_right
    with soft_dissolve
    n "This time the Wanderer does not stop at the door. He walks through and falls into step beside the Echo, not touching him, close enough to."
    echo "(without looking) You’re not hovering."
    wanderer "I’m walking."
    show echo amused
    with quick_dissolve
    echo "Same thing, in your case."
    wanderer "...Perhaps."

label act2_2_14:
    # DAY 19 · SCENE 2.14 · A House at the Edge of Tatarasuna
    $ set_page(11, 19)
    $ show_title(_("DAY 19 · SCENE 2.14\nA House at the Edge of Tatarasuna"))
    scene bg small_house
    with scene_fade
    n "A boy of about eight sits propped against pillows, wrapped in a blanket twice his size. A barefoot puppet is trying, and failing, to cook rice."
    boy "You’re doing it wrong again."
    puppet "I am following the instructions."
    boy "The instructions say water, Kabu. Not more water."
    puppet "I thought it would help."
    n "The boy laughs, and the laugh turns into a cough. The puppet is at his side before it ends."
    show echo grieving at at_left
    with soft_dissolve
    echo "(from the doorway, almost inaudibly) He called me Kabu."
    mc "Because of Kabukimono?"
    echo "Because he couldn’t say it. He was five when his parents died of the sickness. Three years later he still hadn’t learned to finish the word."
    show echo smile
    with quick_dissolve
    echo "I never corrected him."
    hide echo
    with soft_dissolve
    n "Inside, the boy has stopped coughing. He pulls a crumpled paper from under his pillow and holds it up."
    boy "I drew it. For when the sickness is gone."
    $ show_cg_achievement("child_drawing")
    scene cg child_drawing
    with iris_open
    boy "You’ll live there. With me. As family."
    puppet "I’m a puppet."
    boy "I know."
    puppet "I don’t know how to be a... brother."
    boy "You’re doing it right now, Kabu."
    n "He holds out a small hand, little finger crooked."
    boy "Promise. We’ll live together. Always."
    n "The puppet stares at the finger. After a long moment, he hooks his own around it."
    $ show_cg_achievement("hooked_pinkies")
    scene cg hooked_pinkies
    with scene_fade
    puppet "...Promise."

label act2_2_15:
    # DAY 20 · SCENE 2.15 · The Long Winter
    $ set_page(10, 20)
    $ show_title(_("DAY 20 · SCENE 2.15\nThe Long Winter"))
    scene bg montage
    with scene_fade
    play music audio.six_days fadein 2.0  # “Six Days”: the lullaby, now with a heartbeat under it, getting faster.
    echo "I ran for six days. I found every herb the village had a name for."
    echo "I came back on the sixth night."
    scene bg small_house_dark
    with scene_fade
    n "The puppet stands in the doorway, holding the satchel. He doesn’t come in."
    $ show_cg_achievement("empty_bed")
    scene cg empty_bed
    with scene_fade
    n "The ink around the puppet cracks. Then the ink around the Echo cracks. They are the same crack."
    echo "He promised."
    scene bg small_house_dark
    show echo grieving at at_left
    show wanderer hurt at at_right
    with soft_dissolve
    echo "He was eight. He thought if he said it firmly enough, it would happen. I let him think that."
    echo "I was older. I should have known better. I just wanted him to be right."
    echo "There was nobody to blame. I looked anyway. I kept looking long after I knew there was no one."

    # CHOICE: The crack is under all three of you.
    menu:
        "Stay beside him. Say nothing at all.":
            $ _sel_6 = "A"
            $ bump('m', 1)
        "“Neither of you broke it.”":
            $ _sel_6 = "B"
            $ bump('b', 1)
        "“What was he like?”":
            $ _sel_6 = "C"
            $ bump('w', 1)

    if _sel_6 == 'A':
        n "You stay. The crack stops at your feet. It does not close, but it stops."
    elif _sel_6 == 'B':
        echo "Say that again."
        mc "Neither of you broke it."
        echo "(rough) It feels as though I did."
    elif _sel_6 == 'C':
        show echo smile
        show wanderer soft
        with quick_dissolve
        echo "(a shaky breath) Loud. He was very loud. Like Niwa. He said I held my tea like a funeral."
        wanderer "(softly) You still do."

label act2_2_16:
    # SCENE 2.16 · The Promise
    $ show_title(_("SCENE 2.16\nThe Promise"))
    scene bg house_dawn
    with scene_fade
    play music audio.a_smaller_promise fadein 2.0  # “A Smaller Promise”: solo flute, one clear line.
    show echo cold at at_left
    show wanderer guarded at at_right
    with soft_dissolve
    echo "Promises are what people say when they’re leaving."
    echo "Or when they think they can make someone stop crying."
    echo "Either way, the person left behind has to live with it."
    mc "Then I’ll make a smaller one."
    echo "Quill."
    mc "Not forever. Not ‘always.’ I’m not promising something I can’t control."
    mc "When we reach the last page, I’ll be at the archive door. That’s all I can promise."
    echo "(a short, humorless laugh) That’s a very small promise."
    mc "Yes."
    echo "You think that makes it safer?"
    mc "I think it makes it possible."
    echo "..."

    # CHOICE: The Promise. All options set PROMISE_MADE (the promise has been made;
    menu:
        "Say it plainly, nothing else.":
            $ _sel_7 = "A"
            $ bump('m', 1)
        "Hold out your little finger.":
            $ _sel_7 = "B"
            $ bump('b', 1)
        "“Both of us.” Look at the Wanderer.":
            $ _sel_7 = "C"
            $ bump('w', 1)

    $ promise_made = True

    if _sel_7 == 'A':
        show echo shy
        with quick_dissolve
        echo "(a pause) ...Plain. Fine. Plain I can believe."
    elif _sel_7 == 'B':
        show echo startled
        with quick_dissolve
        n "He looks at the finger the way one looks at a snake, or a gift. He doesn’t take it."
        echo "That’s a child’s thing."
        mc "It’s still a promise."
    elif _sel_7 == 'C':
        show wanderer soft
        with quick_dissolve
        wanderer "(after a beat) I was going to be there anyway."
        wanderer "...Both of us. Fine."
        play sound audio.sfx_page

label act2_2_17:
    # DAY 21 · SCENE 2.17 · The Archive Annex · Night
    $ set_page(9, 21)
    $ show_title(_("DAY 21 · SCENE 2.17\nThe Archive Annex · Night"))
    scene bg annex_night
    with scene_fade
    play music audio.warm_table fadein 2.0  # “Warm Table”: the cello from the dining scene, brighter now.
    show echo cold at at_left
    show wanderer neutral at at_right
    with soft_dissolve
    n "The Echo takes the cup. No sugar. He drinks it all the way down."
    wanderer "You didn’t spit it out."
    echo "I’m not going to dignify that."
    wanderer "You drank all of it."
    show echo shy
    with quick_dissolve
    echo "It’s... acceptable."
    show wanderer soft
    with quick_dissolve
    n "The Wanderer almost smiles. He catches himself. He doesn’t catch himself soon enough."
    n "The Folio lies on the table between the cups. You turn it to the contents page. Three headings in clear ink: The Pavilion. Tatarasuna. The Boy."
    n "And below them, a fourth line. The ink is pale, almost invisible. There is no title. Just a page number: 30."
    show nahida gentle at at_center
    with soft_dissolve
    nahida "(from the doorway, unannounced as ever) Three doors. The Rule of Three says a thing changes on the fourth."
    nahida "I’m afraid that one is not mine to write."
    show nahida serious
    with quick_dissolve
    n "She looks at you."
    nahida "And the Doctor is in Sumeru City. He asked for the archive by name."
    stop music fadeout 1.0
    # END OF ACT 2

    jump act3_3_1

