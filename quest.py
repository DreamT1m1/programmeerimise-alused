from time import sleep


print("LAST SHIFT")
sleep(1)
print("Console adventure · Atmospheric mystery")
sleep(1)

name = input("May I know Your name? ")
print(".", end="", flush=True)
sleep(1)
print(".", end="", flush=True)
sleep(1)
print(".", flush=True)
sleep(1)
print("However. I won't need it in the game.")

YES_OPTS = ["yes", "y", ""]

#Inventory
has_archive_key = False
go_to_archive = False
has_cassete_17 = False
cassete_played = True
has_operators_note = False
has_fuse = False
has_screwdriver = False
answered_phone = False

def show_radio_room_map():
    print("""
        ____________________________
          
        |  RADIO CONTROL ROOM       |
        |--------------------------|
        |  [====]  [====]  [====]  |
        |  |    |  |    |  |    |  |
        |  |____|  |____|  |____|  |
        |                          |
        |       .----------.       |
        |       |  RADIO   |       |
        |       '----------'       |
        |___________________________|
          """)
def show_coridor_map():
    print("""
        ______________________________________
        |                                      |
        |   [ archive ]       [ generator ]    |
        |       ||                 ||          |
        |       ||                 ||          |
        |                                      |
        |                                      |
        |                you                   |
        |                 o                    |
        |                /|\\                  |
        |                / \\                  |
        |______________________________________|
              """)
def show_archive_map():
    print("""
        ___________________________
        |                           |
        |         ARCHIVE           |
        |---------------------------|
        |                           |
        |  [] [] [] [] [] [] []     |
        |  [] [] [] [] [] [] []     |
        |  [] [] [] [] [] [] []     |
        |                           |
        |       .---------.         |
        |       | PHONE   |         |
        |       | RINGING |         |
        |       '---------'         |
        |___________________________|
          """)
def show_generator_room_map():
   print("""
        ____________________________
        |                            |
        |      GENERATOR ROOM        |
        |----------------------------|
        |                            |
        |       .------------.       |
        |       | GENERATOR  |       |
        |       |   [ OFF ]  |       |
        |       '------------'       |
        |                            |
        |  [ TOOLBOX ]   [ PANEL ]   |
        |____________________________|
         """) 
def show_rooftop_map():
    print("""
                          /\\
                         /  \\
                        / || \\
                       /  ||  \\
                          ||
                          ||
                          ||
                      ___ || ___
                     |           |
                     |  ANTENNA  |
                     |___________|

               _________________________
              |                         |
              |        ROOFTOP          |
              |_________________________|
          """)
def show_maintance_panel():
    print("""
           +--------------------------------+
           |       MAINTENANCE PANEL        |
           +--------------------------------+
           |                                |
           |   POWER          [ ON  ]       |
           |                                |
           |   TRANSMISSION   [ ACTIVE ]    |
           |                                |
           |   MANUAL OVERRIDE [ LOCKED ]   |
           |                                |
           |   SIGNAL: ███████████          |
           |                                |
           +--------------------------------+
              """)

if input("Start the game? (y/n) ") in YES_OPTS:
    print("""
      .---------------------------.
      |       LAST  CALL          |
      |                           |
      |      [ 23:47 AM ]         |
      '---------------------------'
          """)
    sleep(1)
    # PRINTING INTRO
    print("""
            It is 11:47 PM.

            Rain taps against the windows of the old radio station. The streets below are empty, and the distant lights of the town flicker through the fog.

            You are alone tonight. Just another shift. Just another few hours before sunrise.

            The radio hums quietly in the background. You reach for your coffee when the speaker suddenly crackles.

            "If you can hear this, do not answer the phone. It already knows you're here."

            The transmission cuts off.

            A few seconds later, a telephone begins ringing somewhere in the building.

            It sounds like the one in the archive.
          """)
    sleep(10)
    # PRINTING RADIO ROOM DESCRIPTION
    print("""
            The control room is filled with the quiet hum of old equipment.

            A large desk sits in the middle of the room, covered in switches, knobs and dusty papers. The monitors glow faintly, displaying nothing but static.

            A clock hangs above the door.

            Its hands are frozen at 11:47.

            There is a microphone on the desk, a small drawer underneath it, and an old radio receiver beside the window.

            You can hear the telephone ringing somewhere down the hallway.
          """)
            
    sleep(10)
    show_radio_room_map()
    sleep(3)
    print("There's some stuff for You to inspect")
    sleep(3)
    print("Remember: there's no so much time.")
    sleep(1)
    print("So think carefully💀")
    sleep(3)
    print("1 - Radio receiver")
    sleep(3)
    print("2 - Desk")
    sleep(3)
    print("3 - Clock")
    sleep(3)
    print("4 - Microphone\n")
    sleep(3)
    try:
        choice = int(input("What You gonna explore? (1/2/3/4) "))
        if choice == 1:
            print("The receiver is still powered on. The frequency indicator is moving on its own.")
            sleep(1)
        # THIS WILL AFFECT THE ENDING
        elif choice == 2:
            print("The desk is covered with old shift reports and coffee stains.\nThere is a key lying on it.")
            if input("Take the key? (y/n) ") in YES_OPTS:
                print("You've taken the key. You now don't know what door does it unlock")
                has_archive_key = True
            sleep(1)
        elif choice == 3:
            print("11:47. The clock hasn't moved in a long time.")
            sleep(1)
        elif choice == 4:
            print("An old microphone connected to the main broadcast system. The red light is off")
            sleep(1)
        else:
            print("Bruh...")
            sleep(1)
        print("Moving to the next room")
    except ValueError:
        print("You seem like You've worked too much or something")
        sleep(1)
        print("Well. Let's pretend You decided to move to the next room")
    sleep(1)

    # PRINTING CORIDOR'S DESCRIPTION 
    print("""
            The hallway is narrow and poorly lit.

            A fluorescent lamp above you flickers every
            few seconds, producing a faint buzzing noise.

            Two doors stand at the opposite end.

            One leads to the archive, the other to the
            generator room.

            The ringing from the archive is louder now.

            Something about this place feels wrong.
            You can't quite explain it.
          """)
    sleep(10)
    show_coridor_map()
    sleep(10)
    # INSPECTING CORIDOR
    print("You look around and see something You can interract with.")
    sleep(3)
    print("1 - Archive Door")
    sleep(3)
    print("2 - Generator Door")
    sleep(3)
    print("3 - Ceiling Light\n")
    sleep(3)
    # CHOOSING WHERE TO GO
    try:
        choice = int(input("What You gonna explore? (1/2/3) "))
        #LAMP
        if choice == 3:
            print("The fluorescent lamp flickers, then briefly goes dark.\nWhen it comes back on, the hallway seems slightly longer than before.")
            print("There's nothing You can do with it.\nYou also cannot unlock the Archive Door unless You have the key.\nSo moving to Generator Room.")
        #STRAIGHT TO GENERATOR ROOM
        elif choice == 2:
            print("Going to the Generator Room")
        #ARCHIVE
        elif choice == 1:
            if has_archive_key:
                print("You remeber You picked some key in previous room.")
                sleep(3)
                print("And the door is unlocked now. Entering the Archive.")
                sleep(3)
                go_to_archive = True
            else:
                print("It's strange but the door is locked.")
                sleep(3)
                print("You don't have anything to unlock it...")
                sleep(3)
                print("So... There's nothing left. Entering the Generator Room")
        else:
            print("You don't even know where to go.")
            sleep(3)
            print("Well... Just going to the Generator Room")
        sleep(3)
    except ValueError:
        print("You can't read, can You?")
        sleep(3)
        print("Let's go to the Generator Room")
        sleep(3)

    #BRANCH - ARCHIVE
    if go_to_archive:
        #PRINTING ARCHIVE DESCRIPTION
            print("""
            The archive smells of dust, old paper and
            something metallic.

            Shelves filled with cassette tapes and old
            documents line the walls.

            Most of them are labeled with dates from
            decades ago.

            A telephone sits on a small table in the corner.

            It is still ringing.

            Beside it lies a half-open cabinet.
            A few tapes have been scattered across the floor.

            You notice a handwritten note on the table.
                  """)
            sleep(10)
            show_archive_map()
            sleep(5)
            print("Again there's a lot of stuff You wanna explore.")
            sleep(3)
            print("1 - Telephone")
            sleep(3)
            print("2 - Cabinet")
            sleep(3)
            print("3 - Handwritten Note")
            sleep(3)
            print("4 - Shelves\n")
            sleep(3)
            try:
                choice = int(input("What You gonna check? (1/2/3/4) "))
                #TELEPHONE
                if choice == 1:
                    print("""
            The phone continues ringing.

            It is an old rotary phone.
            There is no visible cable connected to it.

            You pick up the receiver.

            Silence.

            Then a voice whispers:

            "You shouldn't have come back."

            The voice sounds exactly like yours.

            The line goes dead.

                          """)
                    sleep(10)
                    answered_phone = True
                #CABINET. AFFECTS ENDING
                elif choice == 2:
                    print("""
            Inside the cabinet, you find an old cassette.

            Its label reads:

            SHIFT 17 - DO NOT PLAY
                          """)
                    has_cassete_17 = True
                    sleep(5)
                #NOTE
                elif choice == 3:
                    print("""
            "If the signal returns, do not start the
            broadcast manually.

            We thought it was just a recording.
            It answered us."
                          """)
                    sleep(5)
                #SHELVES
                elif choice == 4:
                    print("""
            Most of the tapes are damaged beyond repair.

            One shelf contains records from seventeen
            years ago.
                          """)
                    sleep(5)
                print("You don't have much time left. Moving to the next room.")
                sleep(3)
            except ValueError:
                print("What did You...")
                sleep(3)
                print("Neverming.")
                sleep(3)
                print("Just moving to the next room.")
                sleep(3)

    #IF YOU FOUND CASSETE BEFORE
    if has_cassete_17:
        print("You've found this strange cassete.")
        sleep(3)
        print("So You decide to play it. That's why You return to the first room.")
        sleep(3)
        show_radio_room_map()
        sleep(5)
        print("You insert the cassette into player.")
        sleep(3)
        print("The machine clicks.")
        sleep(3)
        print("Static fills the room.")
        sleep(3)
        print("Two voices emerge from the recording.")
        sleep(3)
        print("'The signal isn't coming from outside.'")
        sleep(3)
        print("'Then where is it coming from?'")
        sleep(3)
        print("The station itself.")
        sleep(3)
        cassete_played = True
        print("And now...")
        sleep(3)
        print("You're moving to the Generator Room")
        sleep(3)

    #THE GENERATOR ROOM
    # PRINTING GENERATOR ROOM DESCRIPTION
    print("""
            The generator room is cold and smells of oil.

            A large generator stands in the center of
            the room, completely silent.

            A control panel on the wall flashes a red
            warning light.

            The panel appears to be missing a fuse.

            A toolbox rests near the generator.
            Someone left it open.       
        """)
    sleep(10)
    show_generator_room_map()
    sleep(3)
    print("Again You start looking what You can do here.")
    sleep(3)
    print("1 - Generator")
    sleep(3)
    print("2 - Control Panel")
    sleep(3)
    print("3 - Toolbox\n")
    sleep(3)
    try:
        choice = int(input("So... Choose wisely: "))
        #GENERATOR
        if choice == 1:
            print("""
            The generator is completely shut down.

            Without a working fuse, you can't restore
            power to the station.
                  """)
            sleep(3)
        #CONTROL PANEL
        elif choice == 2:
            print("""
            The panel is missing a fuse.

            Its wiring looks old but surprisingly intact.
                  """)
            sleep(3)
        #TOOLBOX. WILL AFFECT ENDING
        elif choice == 3:
            print("""
            Inside the toolbox, you find a screwdriver
            and a spare fuse.
                  """)
            sleep(3)
            print("Now You understand You can do something.")
            sleep(3)
            print("""
            You insert the fuse and close the panel.

            The generator starts with a loud mechanical rumble.

            Lights flicker throughout the station.
            The radio equipment in the control room powers up.

            For a brief moment, you hear a voice
            through the walls:

            "Thank you."
                  """)
            has_screwdriver = True
            has_fuse = True
            sleep(10)
    except ValueError:
       print("Can You just be more careful? ")
       sleep(3)
       print("Well. Doesn't really matter now.")
       sleep(3)
    print("Now moving to the final location...", end=" ", flush=True)
    sleep(3)
    print("Rooftop")
    sleep(3)
    #ROOFTOP
    #PRINTING DESCRIPTION
    print("""
            The rooftop is exposed to the cold night air.

            Rain falls sideways in the wind.

            The town stretches below you, almost entirely dark.

            A large antenna stands near the edge of the roof.

            It is slowly rotating, despite the fact that

            its motor should be disconnected.

            There is a small maintenance panel at its base.

            You can hear a faint voice coming from the antenna.

            It keeps repeating the same words:

            "We can't finish the broadcast until

            someone answers."
          """)
    sleep(10)
    show_rooftop_map()
    sleep(3)
    print("And here You are. The rooftop...")
    sleep(3)
    print("You understand the Antenna is too heavy.")
    sleep(3)
    print("So You can't stop it manually")
    sleep(3)
    print("Its metal frame vibrates with a strange electrical hum.")
    sleep(3)
    print("You notice that the movement seems to follow the rhythm of the voice.")
    sleep(3)
    print("Something is transmitting through it...")
    sleep(3)
    print("You see a transmitter. And You have to interract with it.")
    sleep(3)
    print("Inside, you can see several switches, wires and a small transmitter unit")
    sleep(3)
    print("A warning label reads:")
    sleep(3)
    print("DO NOT INTERRUPT THE TRANSMISSION.")
    sleep(3)
    print("There are main controls:")
    sleep(3)
    if has_screwdriver:
        print("[ ANTENNA (Disconnect)]", end=" ", flush=True)
    sleep(3)
    print("[ MANUAL OVERRIDE ]")
    sleep(3)
    show_maintance_panel()
    sleep(3)

    try: 
        #SECRET ENDING: THE LAST SHIFT
        if cassete_played and has_fuse:
            print("Before touching any of controls, You remember You found:")
            sleep(3)
            print("CASSETTE", end=" ", flush=True)
            sleep(3)
            print("FUSE")
            sleep(3)
            print("So... You decide to stop the transmission.")
            sleep(3)
            print("You examine the transmitter.")
            sleep(3)
            print("You decide not to start the broadcast manually.")
            sleep(3)
            print("You take Cassette 17 from Your inventory.")
            sleep(3)
            print("The transmitter has an old cassette slot.")
            sleep(3)
            print("You insert the tape and start recording.")
            sleep(3)
            print("You... Do not speak...")
            sleep(5)
            print("You've reached the best ending: THE LAST SHIFT")
            sleep(5)
            print(f"Congrats, {name} ;)")

        choice = int(input("So... What will You choose? (Enter a number) ")) 
        #ENDING: ANSWER
        if choice == 3:
            print("You chose... MANUAL OVERRIDE")
            sleep(3)
            if answered_phone:
                print("""
            You activate the manual override.

            The microphone indicator turns red.

            A familiar voice speaks through the transmitter.

            "You're finally here."
                      """)
            else:
                print("""
            A voice emerges from the speakers.

            "Who are you?"

            It sounds almost human.
                      """)
            sleep(5)
            print("The next morning, the radio station continues broadcasting as usual.")
            sleep(3)
            print("Nobody reports anything unusual.")
            sleep(3)
            print("The shift log contains a new entry.")
            sleep(5)
            print("OPERATOR: UNKOWN")
            sleep(5)
            print("STATUS: MISSING")
            sleep(5)
            print("Somewhere in the static")
            sleep(5)
            print("Your voice")
            sleep(5)
            print("Is still waiting for the answer...")
            print(5)
            print("You've reached BAD ending: ANSWER")
        #ENDING: SILENCE
        if choice == 2: 
            print("You take the screwdriver and open the maintenance panel.")
            sleep(3)
            print("Inside, several cables connect the transmitter to the antenna.")
            sleep(3)
            print("You locate the main transmission line")
            sleep(3)
            print("The moment you begin loosening the connector, the voice becomes louder.")
            sleep(3)
            print("Wait...")
            sleep(5)
            print("You return to the control room and collect your stuff.")
            print(3)
            print("The clock above the door finally starts moving again.")
            sleep(3)
            print("06:00 AM")
            sleep(3)
            print("Your shift is over.")
            sleep(3)
            print("You leave the building without looking back.")
            sleep(3)
            print("A few days later, the radio station is permanently shut down.")
            sleep(3)
            print("Nobody evers asks what happened that night.")
            sleep(3)
            print("And nobody ever hears that voice again...")
            sleep(5)
            print("You've reached a SAFE ending: SILENCE")    
    except ValueError:
        print("Bro, U dead.💩")

