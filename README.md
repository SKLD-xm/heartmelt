# heartmelt
A prototype: Befriend four cute ice cream humanoids before they melt away in this sweet visual novel. A partner project!
</p>No artificial intelligence has been used in the programming or artwork of this game.</p>

<img src=game/menuscreenshot.png>


The idea for this game was originally created 3 years ago! Although most of them haven't made an occurrence, all of the characters in this game are original characters we've made bonded together over. This is our first time developing a game together, and we thought there would be no other perfect contender for our first game. Below are personal reasons why we've made this game and use the Ren'Py engine in particular:

## 2by/tobie/nyanpixels:
  I'm a complete coding newbie!!! This is the first coding project I've ever worked on ^_^
I decided to use Ren'Py, as it is even easier than Python and is therefore a great way to start learning how to think in code.
I handled all of the visual direction, which includes drawing all the art and customizing the UI (I didn't do the animations, though). I also wrote the script and planned out every aspect of the project. The most challenging part was writing the main menu, as there was a lot of confusing language being thrown around and I had to jump around files a lot! ><;

## sata/skld-xm:
Hi! I'm a hobbyist musician (foremostly) and scarcely active programmer. I do music much more than I code, but this is certainly not the first time I've worked on anything; though it is the first time I've attempted to write an actual game outside of my encounters with Luau. I wrote the music (only one song, oops!) and created some of the uncredited SFX for this game.<br>
I agreed to using Ren'Py because I thought it would be trivial enough where both of us could work it but also deep enough for it to present a learning experience for me inasmuch as it exposes its Pygame-like API (for creator-defined displayables/CDDs) and allows for custom OpenGL shaders. I wrote all of the code that animates the main menu in GLSL and RenPy's ATL, alongside the one working minigame that operates as a CDD.<br>
Certainly, the most challenging part was ~~reading the documentation~~ writing the minigame, as I had to (expectedly) write game logic from scratch (e.g. frame delta time), but that wasn't actually difficult. It was fun to write that, since there is no true game world within Ren'Py - virtually all elements exist as instances of the 'Displayable' class. I am now much more comfortable in Ren'Py than I was a couple of days ago and I hope to carry that knowledge on the next project I'm working on for Taiyaki right now! 

<img src=game/gamescreenshot.png>


# Controls:
<p>Only a mouse is truly needed to play the game. This game is only playable on computers</p>

<p>When playing a game, right-click or press the escape key to enter the game menu. The game menu gives the following choices:
<ul>
  <li> Return: Returns to the game.</p>
  <li>Save Game: Allows you to save a game by clicking on a save slot.</li>
  <li>Load Game: Allows you to load a game by clicking on a save slot. Clicking on "Auto" accesses the automatic save slots.</li> 
</ul>
  <p> Here are the options in the main menu:</p>
  <ul>
  <li>Preferences: Changes the game preferences (options/configuration)</li>
  <li>Display: Switches between fullscreen and windowed mode.</li>
  <li>Transitions: Controls the display of transitions between game screens.</li>
  <li>Text Speed: Controls the rate at which text displays. The further to the right this slider is, the faster the text will display. All the way to the right causes text to be shown instantly.</li>
  <li>Joystick: Lets you control the game using a joystick.</li> 
  <li>Skip: Chooses between skipping messages that have been already seen (in any play through the game), and skipping all messages.</li> 
  <li>Begin Skipping: Returns to the game, while skipping.</li> 
  <li>After Choices: Controls if skipping stops upon reaching a menu.</li> 
  <li>Auto-Forward Time: Controls automatic advance. The further to the left this slider is, the shorter the amount of time before   the game advances. All the way to the right means text will never auto-forward.</li> 
  <li>Music, Sound, and Voice Volume: Controls the volume of the Music, Sound effect, and Voice channels, respectively. The further to the right these are, the louder the volume.</li> 
</ul>

# Key and mouse bindings
<ul>
  <li>Left-click, Enter: Advances through the game, activates menu choices, buttons, and sliders.</li> 
  <li>Space: Advances through the game, but does not activate choices.</li> 
  <li>Arrow Keys: Selects menu choices, buttons, and sliders.</li> 
  <li>Ctrl: Causes skipping to occur while the ctrl key is held down.</li> 
  <li>Tab: Toggles skipping, causing it to occur until tab is pressed again.</li> 
  <li>Mousewheel-Up, PageUp: Causes rollback to occur. Rollback reverses the game back in time, showing prior text and even allowing   menu choices to be changed.</li> 
  <li>Mousewheel-Down, PageDown:Causes rollforward to occur, cancelling out a previous rollback.</li> 
  <li>Right-click, Escape: Enters the game menu. When in the game menu, returns to the game.</li> 
  <li>Middle-click, H: Hides the text window and other transient displays.</li> 
  <li>F: Toggles fullscreen mode. </li>
  <li>S: Takes a screenshot.</li>
  <li>Alt-H, Command-H: Hides (iconifies) the window.</li> 
  <li>Alt-F4, Command-Q: Quits the game.</li> 
  <li>Delete: When a save slot is selected, deletes that save slot.</li> 
</ul>

# How to run and play:
  <p>Head to <a href= "https://nyanpixels.itch.io/heartmelt">https://nyanpixels.itch.io/heartmelt</a>. There, download the game ("Heartmelt-1.0-pc.zip" if you use Windows, "Heartmelt-1.0-mac.zip" if you are using a Mac device). The downloaded ZIP will usually be in your "Downloads" folder. Right-click the file and extract the ZIP. Now, open your extracted folder. Inside you will find various files- "Heartmelt" is the one you need to open to play the game (it has no .py or .sh ending). Its type should be listed as an Application.</p>
    
  <p> After you open the game (your desktop may give you a warning- press on!), you can click to navigate the main menu. You can go to preferences to change your preferred settings, then simply click start to start the story (which is still a prototype)!</p>
