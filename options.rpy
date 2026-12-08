## This template version is 5.1.0. When asked to provide the template version
## you are using, give them this version number. 
### DO NOT REMOVE OR CHANGE THE ABOVE COMMENT. ###

## options.rpy
# This file customizes what your mod is and how it starts and builds!

# This controls what your mod is called.
define config.name = "Doki Doki Literature Club! v3"

# This controls whether you want your mod name to show in the main menu.
# If your mod name is big, it is suggested to turn this off.
define gui.show_name = False

# This controls the version number of your mod.
define config.version = "3.0"

# This adds information about your mod in the About screen.
# DDLC does not have a 'About' screen so you can leave this blank.
define gui.about = _("")

# This control the name of your mod build when you package your mod
# in the Ren'Py Launcher or DDMM (Doki Doki Mod Maker).
# Note:
#   The build name is ASCII only so no numbers, spaces, or semicolons.
#   Example: Doki Doki Yuri Time to DokiDokiYuriTime
define build.name = "DDLC-MDD.ZLIVE.ZABA"

# This configures whether your mod has sound effects.
define config.has_sound = True

# This configures whether your mod has music.
define config.has_music = True

# This configures whether your mod has voices.
define config.has_voice = True

# These are the voice files associated with dialogue line identifiers.
init python:
    def resolve_auto_voice(voice_id):
        if not voice_id:
            return None

        parts = voice_id.split("_", 2)
        if len(parts) < 3:
            return None

        chapter = parts[0]
        characters = parts[1]

        for character in characters:
            nested_path = "mod_assets/va/{}/{}/{}.ogg".format(
                chapter, character, voice_id
            )
            if renpy.loadable(nested_path, directory="audio"):
                return nested_path

        flat_path = "mod_assets/va/{id}.ogg".format(id=voice_id)
        if renpy.loadable(flat_path, directory="audio"):
            return flat_path

        return None

    config.auto_voice = resolve_auto_voice

# El slider de retraso se conserva para futuras configuraciones.
default persistent.auto_voice_skip_resume_delay = 0.0
default preferences.voice_after_game_menu = True

# This configures what music will play when you launch your mod and in the 
# main menu.
define config.main_menu_music = audio.t1

# These variables control the transition effects of DDLC when entering and exiting
# a menu.
#   config.enter_transition controls the effect seen when entering the game menu.
#   config.exit_transition controls the effect when returning to the game.
#   Dissolve(X) dissolves the menu or last screen by X seconds.
define config.enter_transition = Dissolve(.2)
define config.exit_transition = Dissolve(.2)

# This controls the transition effect of DDLC after loading the game.
define config.after_load_transition = None

# This controls the transition effect when your mod has reached the end of its' story.
define config.end_game_transition = Dissolve(.5)

# This controls the textbox that the characters use to speak.
#   "auto" sets the textbox to hide during scenes and show when a character speaks
#   "show" sets the textbox to show at all times
#   "hide" only shows dialogue when a character speaks.
define config.window = "auto"

# This controls the transition effects of the textbox.
#   config.window_show_transition controls the effect when the textbox is shown.
#   config.window_hide_transition controls the effect when the textbox is hidden.
#   Dissolve(X) dissolves the menu or last screen by X seconds.
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

# This sets the text speed of your mod.
default preferences.text_cps = 50

# This controls the auto-text forward speed of your mod.
default preferences.afm_time = 15

# This controls the audio level of your mod.
default preferences.music_volume = 0.75
default preferences.sfx_volume = 0.75

# This controls the save folder name of your mod.
# Finding your Saves:
#   Windows: %AppData%/RenPy/
#   macOS: $HOME/Library/RenPy/ (Un-hide the Library Folder)
#   Linux: $HOME/.renpy/
define config.save_directory = "DDLCModTemplateTwo-Py3"

# This controls the window logo of your mod.
define config.window_icon = "mod_assets/window_icon.png"

# This controls whether your mod allows the player to skip dialogue.
define config.allow_skipping = True

# This controls whether your mod saves automatically.
define config.has_autosave = False

# This controls whether you mod saves automatically when quitting the game.
define config.autosave_on_quit = False

# This controls the number of slots auto-save can use for saving the game.
define config.autosave_slots = 0

# This controls whether the player can rollback to the previous dialogue in-game.
define config.rollback_enabled = config.developer

# These variables controls the layers placement of screens, images, and more. 
# It is highly recommended to leave these variables alone.
define config.layers = [ 'master', 'transient', 'screens', 'overlay', 'front' ]
define config.image_cache_size = 8
define config.predict_statements = 50
define config.menu_clear_layers = ["front"]

init python:
    _voice_was_skipping = False

    if config.developer:
        config.keymap["rollback"].append("anyrepeat_K_KP_MINUS")

    if len(renpy.loadsave.location.locations) > 1: del(renpy.loadsave.location.locations[1])
    renpy.game.preferences.pad_enabled = False

    def play_voice_preview():
        voice_file = "mod_assets/va/ch0_s_1.ogg"
        if renpy.loadable("mod_assets/va/ch0/s/ch0_s_1.ogg", directory="audio"):
            voice_file = "mod_assets/va/ch0/s/ch0_s_1.ogg"

        voice_file = "<from 0.8>{}".format(voice_file) 

        voice_delay = max(0.0, float(persistent.auto_voice_skip_resume_delay))
        if voice_delay > 0:
            renpy.sound.play([
                "<silence {}>".format(voice_delay),
                voice_file,
            ], channel="voice")
        else:
            renpy.sound.play(voice_file, channel="voice")

    def game_menu_check():
        if quick_menu: renpy.call_in_new_context('_game_menu')

    config.game_menu_action = game_menu_check

    def force_integer_multiplier(width, height):
        if float(width) / float(height) < float(config.screen_width) / float(config.screen_height):
            return (width, float(width) / (float(config.screen_width) / float(config.screen_height)))
        else:
            return (float(height) * (float(config.screen_width) / float(config.screen_height)), height)

    def get_voice_auto_file():
            context = renpy.game.context()

            for voice_id in (
                getattr(context, "translate_identifier", None),
                getattr(context, "alternate_translate_identifier", None),
                getattr(context, "deferred_translate_identifier", None),
            ):
                if not voice_id:
                    continue

                parts = voice_id.split("_", 2)
                if len(parts) >= 3:
                    chapter = parts[0]
                    characters = parts[1]

                    for character in characters:
                        nested = "mod_assets/va/{}/{}/{}.ogg".format(
                            chapter, character, voice_id
                        )
                        if renpy.loadable(nested, directory="audio"):
                            return nested

                flat = "mod_assets/va/{id}.ogg".format(id=voice_id)
                if renpy.loadable(flat, directory="audio"):
                    return flat

            return None

    def apply_voice_delay():
        global _voice_was_skipping

        in_game_menu = getattr(renpy.context(), "_menu", False)
        voice_paused = renpy.music.get_pause(channel="voice")

        if in_game_menu:
            if (
                not voice_paused
                and getattr(store._voice, "playing_info", None) is not None
                and renpy.sound.is_playing(channel="voice")
            ):
                renpy.music.set_pause(True, channel="voice")
            return

        if voice_paused:
            renpy.music.set_pause(False, channel="voice")
            return

        if config.skipping:
            _voice_was_skipping = True
            renpy.sound.stop(channel="voice")
            return

        voice_after_skip = _voice_was_skipping
        _voice_was_skipping = False

        voice_file = get_voice_auto_file()
        if voice_file is None:
            renpy.sound.stop(channel="voice")
            return

        voice_tag = getattr(store._voice, "tag", None)
        if voice_tag and voice_tag in persistent._voice_mute:
            renpy.sound.stop(channel="voice")
            return

        if voice_tag:
            volume = persistent._character_volume.get(voice_tag, 1.0)
            if not volume:
                renpy.sound.stop(channel="voice")
                return

        voice_file = "<from 0.8>{}".format(voice_file)

        voice_delay = max(0.0, float(persistent.auto_voice_skip_resume_delay))
        if voice_after_skip:
            voice_delay = max(0.05, voice_delay)

        if voice_delay > 0:
            renpy.sound.play([
                "<silence {}>".format(voice_delay),
                voice_file,
            ], channel="voice")
        else:
            renpy.sound.play(voice_file, channel="voice")

    config.start_interact_callbacks.append(apply_voice_delay)

## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution files.

init python:
    ## The following variables take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base directory,
    ## with and without a leading /. If multiple patterns match, the first is
    ## used.
    ##
    ## In a pattern:
    ##  * matches all characters, except the directory separator.
    ##  ** matches all characters, including the directory separator.
    ##
    ## Examples:
    ##  "*.txt" matches txt files in the base directory.
    ##  "game/**.ogg" matches ogg files in the game directory or any of its
    ## subdirectories.
    ##  "**.psd" matches psd files anywhere in the project.

    # These variables declare the packages to build your mod that is Team Salvato
    # IPG compliant. Do not mess with these variables whatsoever.
    build.package("Renpy8-DDLCMod", 'zip', 'windows linux mac renpy mod',
        description="Ren'Py 8 DDLC Compliant Mod")

    # These variables declare the archives that will be made to your packaged mod.
    # To add another archive, make a build.archive variable like in this example:
    build.archive("scripts", 'mod')
    build.archive("mod_assets", 'mod')

    # Do not touch these lines. This is so Ren'Py can add your mods' py file
    # and a special launcher for Linux and macOS to run your mod. 
    build.renpy_patterns.remove(('renpy.py', ['all']))
    build.classify_renpy("renpy.py", "renpy all")
    
    build.early_base_patterns.remove(('*.sh', None))
    build.classify("LinuxLauncher.sh", "linux") ## Linux Launcher Script
    build.classify("*.sh", None)
    
    #############################################################
    # These variables classify packages for PC platforms.
    build.classify("game/mod_assets/**", "mod_assets")
    build.classify("game/presplash.png", "scripts")
    build.classify("game/**.rpyc", "scripts")
    build.classify("game/README.md", None)
    build.classify("game/**/README.md", None)
    build.classify("game/**.txt", "scripts all")
    build.classify("game/**.chr", "scripts all")
    build.classify("game/tl/**", "scripts all") ## Translation Folder
    build.classify("game/gui/window_icon.png", "android")

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**.rpy', None)
    build.classify('**.psd', None)
    build.classify('**.sublime-project', None)
    build.classify('**.sublime-workspace', None)
    build.classify('/music/*.*', None)
    build.classify('script-regex.txt', None)
    build.classify('/game/10', None)
    build.classify('/game/cache/*.*', None)
    build.classify('**.rpa', None)
    build.classify('README.html','mod all')
    build.classify('README.linux', 'linux')

    # Exclude all base DDLC and Android port assets from distribution
    build.classify("game/images/**", None)
    build.classify("game/gui/**", None)
    build.classify("game/fonts/**", None)
    build.classify("game/bgm/**", None)
    build.classify("game/sfx/**", None)
    build.classify("**.rpa", None)
   
    # This sets' README.html as documentation
    build.documentation('README.html')

    build.android_permissions = [ 'android.permission.READ_EXTERNAL_STORAGE', 'android.permission.WRITE_EXTERNAL_STORAGE' ]