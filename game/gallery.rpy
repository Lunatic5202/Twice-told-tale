################################################################################
## Twice-Told Tale - Collection
################################################################################
##
## Progress that outlives a single save: the endings you've reached ("Pages
## Collected"), the illustrations you've seen (Gallery), and the score you've
## heard (Music Room). Unlocks are stored in `persistent`, so they survive new
## games, and are recorded automatically as you play.

## ---- Persistence -----------------------------------------------------------

default persistent.endings_seen = set()
default persistent.cgs_seen = set()
default persistent.music_seen = set()


init python:

    def unlock_cg(name):
        if name in CG_BY_NAME and name not in persistent.cgs_seen:
            persistent.cgs_seen.add(name)
            renpy.save_persistent()

    def unlock_music(cue):
        if cue in MUSIC_NAMES and cue not in persistent.music_seen:
            persistent.music_seen.add(cue)
            renpy.save_persistent()

    def record_ending(eid):
        if eid not in persistent.endings_seen:
            persistent.endings_seen.add(eid)
            renpy.save_persistent()

    ## Titles that can't be rebuilt from the cue id: apostrophes, small
    ## words and punctuation, spelled as the score's own titles.
    _MUSIC_TITLES = {
        "hat_guy_reprise": "Hat Guy (Reprise)",
        "warm_table_reprise": "Warm Table (Reprise)",
        "reprise_clean_instruments": "Reprise: Clean Instruments",
        "the_doctor_s_hour": "The Doctor's Hour",
        "what_we_can_t_take_back": "What We Can't Take Back",
        "a_name_is_a_small_thing": "A Name Is a Small Thing",
        "page_walk": "Page-Walk",
        "three_hundred_and_eleven": "Three Hundred and Eleven",
        "what_he_can_t_read": "What He Can't Read",
        "which_of_us": "Which of Us",
    }

    def _pretty_cue(cue):
        """Turn a cue id into a display title, e.g. six_days -> Six Days."""
        if cue in _MUSIC_TITLES:
            return _MUSIC_TITLES[cue]
        return " ".join(w[:1].upper() + w[1:] for w in cue.split("_"))

    def _track_discoveries():
        """Runs at the start of every interaction; records CGs on screen and
        the music currently playing."""
        try:
            for attr in renpy.get_attributes("cg", "master", ()):
                if attr in CG_BY_NAME:
                    unlock_cg(attr)
            cur = renpy.music.get_playing("music")
            if cur:
                base = cur.replace("\\", "/").rsplit("/", 1)[-1].rsplit(".", 1)[0]
                if base in MUSIC_NAMES:
                    unlock_music(base)
        except Exception:
            pass

    config.start_interact_callbacks.append(_track_discoveries)


## ---- Catalogues ------------------------------------------------------------

init python:

    ENDINGS = [
        dict(id="wanderer", code="A", title=_("Her Name"), tone=_("Warm"),
             cg="ending_wanderer",
             line=_("You wrote the Wanderer's name, and the ink held.")),
        dict(id="scaramouche", code="B", title=_("The Lamp-Keeper"), tone=_("Bittersweet"),
             cg="ending_scaramouche",
             line=_("You wrote the Echo's true name, and the hat changed hands.")),
        dict(id="true", code="C", title=_("The Passenger"), tone=_("Golden"),
             cg="ending_true",
             line=_("You set the pen down and let them write it together.")),
        dict(id="gnosis_box", code="F", title=_("The Gnosis Box"), tone=_("Horror"),
             cg="gnosis_violet",
             line=_("You wanted to know what was inside.")),
        dict(id="burned_pages", code="G", title=_("Burned Pages"), tone=_("Tragedy"),
             cg="first_page_burn",
             line=_("You reached for the door and left them to finish the page.")),
        dict(id="blank_page", code="H", title=_("Blank Page"), tone=_("Existential"),
             cg="blank_dot",
             line=_("Nothing was written. The page remains.")),
        dict(id="neutral", code="N", title=_("Margins"), tone=_("Open"),
             cg="folio_page",
             line=_("The Echo finished it, in his own hand.")),
        dict(id="archivist", code="1", title=_("The Archivist's Fee"), tone=_("Cold"),
             cg="folio_black",
             line=_("The Doctor kept a very small fee: one page.")),
        dict(id="burn_it_down", code="2", title=_("Burn It Down"), tone=_("Violent"),
             cg="margin_door_shut",
             line=_("You pulled the Folio apart. The paper screamed.")),
        dict(id="quiet_page", code="3", title=_("The Quiet Page"), tone=_("Still"),
             cg="empty_bed",
             line=_("The Echo waited at the door. You were not there.")),
    ]

    CGS = [
        dict(name="prologue_echo", title=_("The Echo")),
        dict(name="prologue_tea", title=_("The Tea")),
        dict(name="folio_page", title=_("The Folio Page")),
        dict(name="first_page_burn", title=_("The First Page Burns")),
        dict(name="nahida_between", title=_("Nahida Between Them")),
        dict(name="wanderer_soup", title=_("Wanderer's Soup")),
        dict(name="margin_door", title=_("The Margin Door")),
        dict(name="gold_feather", title=_("The Gold Feather")),
        dict(name="sword_dance", title=_("The Sword Dance")),
        dict(name="puppet_furnace", title=_("The Puppet in the Furnace")),
        dict(name="sleeping_puppet", title=_("The Sleeping Puppet")),
        dict(name="raiden_yae", title=_("Raiden & Yae")),
        dict(name="niwa_note", title=_("Niwa's Note")),
        dict(name="child_drawing", title=_("The Child's Drawing")),
        dict(name="hooked_pinkies", title=_("Hooked Pinkies")),
        dict(name="empty_bed", title=_("The Empty Bed")),
        dict(name="black_case", title=_("The Black Case")),
        dict(name="gnosis_violet", title=_("The Gnosis, Violet")),
        dict(name="glass_cell", title=_("The Glass Cell")),
        dict(name="two_palms", title=_("Two Palms")),
        dict(name="doctor_lane", title=_("The Doctor's Lane")),
        dict(name="echo_bowed", title=_("The Bow")),
        dict(name="wanderer_echo_on_page", title=_("Wanderer & Echo, on the Page")),
        dict(name="ending_wanderer", title=_("Ending · Her Name")),
        dict(name="ending_scaramouche", title=_("Ending · The Lamp-Keeper")),
        dict(name="ending_true", title=_("Ending · The Passenger")),
        dict(name="folio_black", title=_("The Folio Goes Black")),
        dict(name="margin_door_shut", title=_("The Margin Door, Shut")),
        dict(name="blank_dot", title=_("The Blank Dot")),
    ]

    CG_BY_NAME = set(c["name"] for c in CGS)
    for _c in CGS:
        _c["path"] = "images/cg/%s.png" % _c["name"]

    _MUSIC_ORDER = [
        "marginalia", "marginalia_dawn", "double_trouble", "hat_guy",
        "hat_guy_reprise", "warm_table", "warm_table_reprise", "the_boy",
        "a_smaller_promise", "clean_instruments", "reprise_clean_instruments",
        "the_doctor_s_hour", "the_old_dawn", "what_i_never_said",
        "the_thing_unsaid", "six_days", "three_pages", "the_last_evening",
        "what_we_can_t_take_back", "a_name_is_a_small_thing",
        "what_he_built_from_nothing", "the_margin_door", "page_walk", "escher",
        "mechanical_ears", "quiet", "rumors", "slumber", "smoke", "sword_dance",
        "tatarasuna", "the_table", "three_hundred_and_eleven",
        "what_he_can_t_read", "what_he_kept", "what_i_remember",
        "what_was_written", "which_of_us",
    ]

    MUSIC = [dict(cue=c, title=_pretty_cue(c),
                  path="audio/music/%s.ogg" % c) for c in _MUSIC_ORDER]
    MUSIC_NAMES = set(_MUSIC_ORDER)


init python:

    def ending_info(eid):
        """The ENDINGS row for an ending id, or a blank stand-in."""
        for e in ENDINGS:
            if e["id"] == eid:
                return e
        return dict(id=eid, code="", title="", tone="", cg=None, line="")

    def endings_found():
        return sum(1 for e in ENDINGS if e["id"] in persistent.endings_seen)

    def cgs_found():
        return sum(1 for c in CGS if c["name"] in persistent.cgs_seen)

    def music_found():
        return sum(1 for m in MUSIC if m["cue"] in persistent.music_seen)


################################################################################
## Screens
################################################################################

## Pages Collected #############################################################

screen endings_gallery():

    tag menu

    use game_menu(_("Pages Collected"), scroll="viewport"):

        style_prefix "collection"

        vbox:
            spacing 18

            text _("The Folio keeps every ending you reach. [endings_found()] of [len(ENDINGS)] pages collected.")

            for e in ENDINGS:

                $ _seen = e["id"] in persistent.endings_seen

                frame:
                    background Solid("#12121add")
                    padding (22, 16)
                    xfill True

                    hbox:
                        spacing 22

                        ## The page's marginal index.
                        text e["code"]:
                            size 40
                            color (gui.accent_color if _seen else "#3a3a44")
                            min_width 46

                        vbox:
                            spacing 4
                            if _seen:
                                text "%s  ·  %s" % (__(e["title"]), __(e["tone"])):
                                    color "#e6dfd0"
                                    size 32
                                text e["line"]:
                                    color "#a49b8b"
                                    size 24
                            else:
                                text _("· · ·  not yet written"):
                                    color "#5a5560"
                                    size 30


## Gallery (CGs) ###############################################################

screen cg_gallery():

    tag menu

    use game_menu(_("Gallery"), scroll="viewport"):

        style_prefix "collection"

        vbox:
            spacing 16

            text _("Illustrations you've seen. [cgs_found()] of [len(CGS)] collected.")

            for row in range(0, len(CGS), 3):

                hbox:
                    spacing 16

                    for c in CGS[row:row + 3]:

                        $ _seen = c["name"] in persistent.cgs_seen

                        button:
                            xysize (282, 178)
                            background Solid("#12121add")
                            padding (0, 0)
                            action (Show("cg_viewer", name=c["name"]) if _seen else NullAction())

                            if _seen:
                                add c["path"]:
                                    xysize (282, 158)
                                    align (0.5, 0.0)
                                text c["title"]:
                                    size 17
                                    color "#cfc7b8"
                                    align (0.5, 1.0)
                            else:
                                text "?":
                                    size 60
                                    color "#33333e"
                                    align (0.5, 0.5)


screen cg_viewer(name=None):

    modal True
    zorder 150

    add "images/cg/%s.png" % name

    key "dismiss" action Hide("cg_viewer")
    key "game_menu" action Hide("cg_viewer")

    button:
        background None
        xfill True
        yfill True
        action Hide("cg_viewer")

    text _("click anywhere to close"):
        xalign 0.5
        yalign 0.985
        size 18
        color "#ffffff88"


## Music Room ##################################################################

screen music_room():

    tag menu

    use game_menu(_("Music Room"), scroll="viewport"):

        style_prefix "collection"

        vbox:
            spacing 10

            text _("The score, as you unlock it. [music_found()] of [len(MUSIC)] tracks.")

            textbutton _("Stop the music"):
                action Stop("music")

            null height 6

            for m in MUSIC:

                $ _seen = m["cue"] in persistent.music_seen

                if _seen:
                    textbutton m["title"] action Play("music", m["path"])
                else:
                    text "· · ·  %s" % __(m["title"]):
                        color "#3a3a44"


style collection_text is gui_text
style collection_button is gui_button
style collection_button_text is gui_button_text

style collection_text:
    color "#cfc7b8"
    size 26

style collection_button_text:
    color "#cfc7b8"
    hover_color gui.accent_color
    size 30
