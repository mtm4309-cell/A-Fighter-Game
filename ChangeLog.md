### The purpose of this file is to record all the changes that have occurred within this project ###


|||| Changes Made |||

      Date: 11 / 07 / 2026:
            1) Finally fixing the attack mechanic for the player [player.py] ----> Initially, when the player would press the 'Q' button, the attack animation would play continuously with no end. Now, thanks to some boolean operations and editing the animate() function, the attack animation only plays once when the button is pressed, and if the player needs to attack again, the button has to be pressed again
            
            2) Adding the attack mechanic for the enemy [enemy.py] ---> The enemy has two radii associated with it, where if the player crosses any of those two radii, the enemy acts accordingly; If the player crosses the attack radius, the enemy shall play the attack animation. I also changed the value of the radius to make it easier for the enemy to damage the player  

            3) Adding attack sound effect for enemy [enemy.py] ---> I added the attack sound effect for the enemy that plays alongside the animation, though it is currently a bit rusty, it does the job 


      Date: 14 / 07 / 2026:
            1) Refining the Attack Animation and Sound Effect of the Enemy [enemy.py] ---> Before the changes, there would be a delay between the animation and the sound effect and the sound would be continous even if the player escaped from the enemy. By increasing the animation speed by a small margin (0.15 --> 0.175), and setting the relevant variable false if the player enters the notice radius, the attack animation is alot more smoother leading to a more cohesive experience for the player

            2) One of the attacks the player can choose is the blue blast; today I drew its animation and the button for which the player must press for the attack to occur, using aseprite. 

      Date: 15 / 07 / 2026:
            1) Refining the buttons for the Blue Blast and the Purple Blast --> For the Blue Blast, a design for when the player presses that button and when it is not selected was drawn, and likewise for the Purple Blast
            2) Changing the Jump Height --> Initially, if the player were to jump, it would still be in the proximity of the enemy, but by increasing it, no unnecessary damage will be afflicted onto the player.

      Date: 27 / 07 / 2026:
            1) Finalising the animation for the Purple Blast
            2) Changing the attack mechanism of the player [player.py] ---> The code initially checks if an attack has been selected, if a selection has not been made, a text will pop up in red asking the player to select an attack.


      Date: 30 / 07 / 2026:
            1) Adding the buttons for both the blue blast and the purple blast on screen --> Initially, the images were 32x32, which was unfortunately too small, hence I transformed the images and so increased its size by a scale factor to 100x100 (3.125x scale factor)
            2) Adding the basic logic for the player's attack [player.py] ---> The player has to first select between the blue blast or the purple blast attack by pressing its relevant button, and then press the attack button to actually initiate the attack. {All that remains is to bring the animation for the attacks and then the collision detection for the player and enemy to complete the attack mechanic}


      Date: 13 / 08 / 2026:
            1) Minimising CPU Utilisation --> Before, there were various places of code where when it is running, it would maximise the Utilisation of the CPU; This would increase the latency of the game, causin more lags and delays, affecting the User Experience. Now, these places have been changed so that the FPS is always at 60, maintaining consistency all across the game.
            2) Refining the Player Health Bar --> The elements regarding the health bar has changed so that its position is consistent for many diffirent players, it has also been designed to improve its aesthetics, trying to give a 'fantasy-like'vibe
            3) Altering coordinates for various assets --> At first, I had given these assets fixed coordinates that would work on my screen. However, this would obviously not work with other screens for other players. Hence, I changed this coordinates from it being fixed to using calculations based on the widths of the player screen, ensuring consistency and improving User Experience.
            4) Refining the Enemy Health Bar --> The Health Bar has been position using the Rect Values of the Enemy sprite so that it is placed 10 pixels above the enemy, and travels with the enemy wherever it goes; Just like the Player Health Bar, the colours that were chosen aee meant to give a 'fantasy-like' vibe 


      Date: 14 / 08 / 2026:
            1) Restructing the Player Attack Code --> Gathered scattered attack code and placed it into the attacking_animation_and_sound_effects() subroutine to streamline debugging and maintenance.
            2) Animation of the Blast Attacks --> Added frame-indexed asset loading and rendering for blue and purple blast attacks.
            3) The Movement of Blast Attacks --> Set up dynamic spawn coordinates based on the player's position, with horizontal movement driven by the player's coordinates and the blast velocity.

      Date: 19 / 08 / 2026:
            1) Adding a cool down for the blasts --> The Problem was that the blast would constantly reset back to the player depending on whether the 'Q' button was pressed; This would increase CPU Utilisation causing more latency. Hence; a cooldown system has been implemented using Pygame clock ticks using nested if statements. [I could restructure the code to using FSM's instead...]
      
      
      Date: 18 / 10 / 2026:     
                  
            1) Refining and cleaning up the attack code in player.py:

                  i)  Instead of having to go over the conditions (the _selected variables) which is looped by a condition (is_blast_released), a concrete variable is used such that the type of the blast chosen by the player is set in stone, such that it doesn't change whilst the attack is flying mid-air.
                  
                  ii) Initially, the attack button being pressed was checked inside the loop, and so the attack logic would be triggered again and again based upon the conditions. Now, the point at which the key was exactly presssed is now checked, so as as to stop rapid re-triggering of the attack logic.

                  iii) Instead of using the relevant dimensions of the screen of the user, I used a 150 pixel offset matching the width of the blast images, ensuring that the blast properly goes away from the screen.  

            2) Changing the point at which both the player and the enemy takes damage from self.rect to 
            self.hitbox in the case of direct contact between the player and the enemy.


      Date : 20 / 10 / 2026:

            1) Fixing the code relating to damage of the enemy by the blast:

                  Initial Issues:
                        i) When the blast would collide with the enemy, the enemy would completely lose its health, though the blast should only causes not that much damage. This was due to the code causing the blast to be in constant collision even if it is not visible on the screen.
                        ii) Two functions were made, one in the player class and the other in the enemy class, though they were not coordinated and rather executed in their own ways, this would cause unnecessary optimisation of the CPU. 
                        iii) Despite the prescence of two diffirent blasts, the damage that would be incurred onto the enemy would still remain the same.
                        
                  Fixes:
                        i) The coordination of both functions such that the function in the player class detects if there is a collision in the first place. The enemy class detects the type of blast from the player class, and then deals the respective damage onto the enemy.
                        ii) Attributes for the blue and purple blasts have been made respectively (though not applied fully for all characteristics) for the damage to be dealt onto the enemy.
                        iii) The stopping of the extra damage being dealt to the enemy the moment at which the collision occurs, via the coordination of the respective functions in the player and enemy class.
            
      Date: 23 / 10 / 2026:

           1) Fixing enemy kick attack timing and damage detection:
              
                  Initial Issues:
                        i) The sound effect would be played at the exact point the enemy goes into attack mode, and so there was a mismatch between the sound and the exact point of contact with the player, which appeared to be dissatisfactory for the user experience.
                        ii) Similar to the issue with the blast affecting the health of the enemy, the player's health would drastically go down whenever the enemy is in attack mode, with no regard as to when the player is actually hit by the kick of the enemy.

                  Fixes:
                        i) For both the instance at which the sound effect is being played and when the player's health goes down, a condition has been placed based upon the frame index of the animation of the enemy attack, which is the 5th-6th frame where there is contact between the enemy and the player. 

            2) Discrepancies between the attack sound effect of both player and enemy

                  Initial Issues:
  
                        i) Whenever the enemy is in attack mode whilst the player is attacking at the same time, the blast sound effects were given a priority over the enemy sound effect, and so the enemy sound effect is not being played yet the animation of the enemy attack is being played
                        ii) The removal of  the pygame.mixer.getbusy() condition allows the enemy's sound to play, but causes repeated playback triggers and overlapping audio, resulting in an unpleasant listening experience.

                  Fixes:
                        i) Dedicating a mixer channel for the enemy attack sound effect and likewise for the player attack sound effects --> The blue blast is assigned to channel 1. The purple blast is assigned to channel 2. The enemy attack sound effect is assigned to channel 3. This ensures that there are no interference between the sound effects if they were to both occur on one instance.
                        ii) Improving the sound channel management by using the condition {"pygame.mixer.Channel(3).gotbusy"} to check whether if the enemy's dedicated sound effect is being played before triggering another playback, removing the unpleasant overlapping of audio, whilst being independent from other sound effects.

            3) Finished the animation for the explosion of the blue blast and the purple blast --> This will happen whenever the blue / purple blast collides with the enemy, the code to implement the animation is yet to be done and the animation will be updated, this is currently a first draft.
      
      Date: 24 / 10 / 2026

            1) Changing the position of the run and the blasts button vertically and their respective dimenstions --> They are now placed next below the health bar, and have been resized so as to not overpower the health bar.  

      Date: 26 / 10 / 2026

            1) Implementation of the explosion animations when the blasts colllide with the enemy.

                  Initial Issue: Although the animation was complete, it would not appear on the screen when the blast collides with the enemy.

                  Fix: Two subroutines were made that works alongside the  collision_of_blast_with_enemy() function to handle the activation and the display of the explosion animation. 
                  
                        i) The first subroutine checks if the blast has been released AND has collided with the enemy. Once those two conditions are fulfilled, then the explosion is to be activated and its coordinates set to match the position of the blast.
                        
                        ii)The second subroutine handles the appropriate explosion animation for their respective blast type, and renders it on the screen. 

            2) Complete Integration of the individual blast attributes into their respective animations

                  Initial Issue : Both blast types were given the same attributes such as the speed at which they travel with, instead of accounting the diffirences between the blue and the purple blast. Essentially, there is no point in making two attacks if there are no diffirences between them. The only exception is the damage they cause to the enemy

                  Fix:
                        i) I removed the self.blast_velocity and self.blast_cooldown variables from the main player class and rather assigned them in the attacking_animation_and_sound_effects() subroutine, so that they do not get in the way when they are reassigned to the relevant blast attribute.
                        ii) I made the blast_attributes variable which gets the relevant properties of the blasts depending on the blast type using the getattr() function, and then brought back the two variables and assigned them to their respective attributes.

            3) Displaying the cooldown time

                  Initial Issue : If the player has attacked once, and is in cooldown, all they are told is that they have to wait for cooldown, but they are not informed of how much time remains, and also due to the lack of information of the time of cooldown, they are more likely to press the attack button, and hence spam it.

                  Fix : Under the condition that the time taken of the last blast and also that of the cooldown is greater than 0, the time in which the cooldown remains for is calculated first in miliseconds and then divided by 1000 to convert into seconds. This is then displayed onto the screen.  

      Date: 27 / 10 / 2026

            1) Making the blast explode when it has not collided with the enemy and has gone out of the screen.
                  Problem : Since the players are confined to the screen that they are in, making the blast to appear that they go out of the screen appearing that they have moved out of the screen gives the game an unappealing look.
                  Fix : I wrote a new subroutine (self.collision_of_blast_with_wall) which first makes a blast_rect, using the appropriate coordinates of the blast, and compares it with the dimensions of the screen (or 0), with which if the conditions are met, is then fed through the other relevant subroutines that bring forth the explosion animation.

            2) Made a potential ideas file to brainstorm some possibilities which if materialised will go on the project checklist.

      Date: 28 / 10 / 2026

            1) Animation and outline for the appearance of the health orb has been completed
            2) New file (and class) has been made to dedicate any sort of upgrades or boosts called 'droppable.py', with which the foundation has been started.
            3) Adding a black outline onto both the blue and purple blasts' explosion, to improve the look of the animation.

      Date: 29 / 10 / 2026:

            1) Completing the foundation for the health orb.

                  i) Adding a collison based collision depending on the rects of both the player and the health orb
                  ii) I update the orb's size and animation to use frames from the health_orb folder, and also manipulating what frames are to be played depending on whether certain conditions are met, such that the animation is only played once and then the image displayed on the screen is to be the final frame, which remains like that up until the player collects the orb.
                  iii) Fixing the maximum recursion depth error which was caused by the cycling between two subroutines in the droppable class.
                  iv) Adding a 20 point health boost which is capped at 100 health.

            [Note: This is still incomplete, as there are still some logic errors present,and I have more ideas regarding it]

      Date: 03 / 11 / 2026:

            1) Adding outlines to the blast to make it more defined, give a more cohesive player experience.
            2) Playing around with the blast speed, to keep the user engaged by making it faster.
            3) Adding a player healing sound effect when they collide with the health orb.
            3) Making a sound effect for when the explosion occurs after collision with enemy or with the wall, with the following:
                  i) Downloading sound effects from Pixabay; the intended vibe was an explosion that felt a bit distant, rather than an 8-bit pixel-like sound, and that was to prevent the inteference between other sound effects, for a more cohesive experience, with the relevant sound effect for the purple blast being more louder / intense as compared to the blue blast.
                  ii) Playing the sound effect from channel 5 using the pygame.mixer function, with a condition based upon the frame index of the explosion.
            
            4) Appending the health orb with the following changes, though the following issues persist:

                  Changes:
                        1) Adding a duration for the health orb, such that the orb should 'disappear' if the player's rect does not collide with the rect of the health orb. This was done using pygame.time function, and likewise, determining for when the health orb should reappear depending on whether a change occured in the player's health.
                        2) Randomising the x coordinate with which the health orb spawns at, rather than one fixed position.

                  Issues:
                        1) Rather than the health orb disappearing, the animation just plays again at a diffirent x coordinate.
                        2) Due to the randomisation of the x coordinate, the health orb position is constantly changing when the player and the enemy health rects collide, hence there are chances that the player's health constantly increase by the moving around of the health orb instead of the player.

      Date: 04 / 11 / 2026

            1) Making the animation for the player healing in both eastwards and westwards.
            2) Implementation of the player healing animation --> This was done via the self.has_player_collected_health_orb in the player class, which is initially set to False, this is set to True in the droppable class, and so the self.status variable of the player changes to '_heal' being included in that variable. The only problem is that the animation is a bit too fast.

      Date: 05 / 11 / 2026

            1) Solved the randomisation of the x coordinate problem in regards to the health orb. This was done by making a subroutine set specfically to set the coordinates and other details of the health orb, which is to be used in the other subroutines necessary. The end result is that the health orb does not unnecessarily move around, but rather is stuck to an x coordinate at that instant.
            2) The health orb stops respawning if the time is done. This was by first setting the condition that there is no change in health, in which a while loop is placed dependent on the current health and the last_health variable of the player are not equal, in which the health orb will respawn AT A DIFFIRENT X COORDINATE.

      Date: 06 / 11 / 2026:
            1) Displaying the duration time remaining for the health orb --> The text is placed right above the rect of the health orb. This makes the health orb more noticebale, and creates a sense of urgency for the player, making them more likely to take the health orb. A boolean variable has been introduced to ensure that for each instance of the health orb appearing, the time resets when necessary. The diffirence between the elapsed time and the duration of the health orb is what is displayed on the screen, just about above the health orb.
            2) Shrinking the rect of the health orb --> The reason for this was becaiuse initially the player would be at a significant distance away from the health orb, and yet somehow the player would be healed. For this reason the horizontal component of the health orb has been shrinked.
            3) Proper Healing animation of the player is played --> This was done by the removal of unnecessary assigning of relevant variables, namely 'player.has_player_collected_health_orb
            4) The animation for an obstacle against the player has started, which is a banana to hurt the player, it is currently incomplete

      Date: 07 / 11 / 2026:
            1) Setting the baseline for the banana peel code - Importing assets and code for animating it [Not yet activated]
            2) Completing the animation of the banana peel.
            3) Causing the enemy to go back when the blast collides with the enemy. This was done by first creating a vector quantity, initially assigned to zero and its assignment changes when the enemy gets hurt by the blast. Following from that, the position of the enemy relative to the player is checked, so as to first determine in what direction the knockback should occur by. Lastly, the x component of the knocback velocity is formed from the two properties of the blast, namely the distance by which enemy is pushed back and the multiplier for the knockback, which is either positive or negative depending on the direction of the enemy, which updates the position of the enemy.
            4) Adding sound effects for both when the enemy gets hurt and for the enemy laughing. Only the enemy getting hurt sound effect has been implemented into the code.
            5) Checking the x component of the position of the enemy to ensure that the enemy doesn't go out of the screen, especially due to the knockback effect.

      Date: 09 / 11 / 2026:
            1) Implementation of the enemy laughing sound effect --> The sound will be played across the game depending on the condition that out of every 500, the number '1' is chosen using the random function. This ensures that the sound effect is properly spaced out whilst being frequent enough, the number '500' may be subject to change.
            2) Animating the enemy getting hurt, which is a total of 5 frames.
            3) Implementing the animation into the code --> This was done by changing the status of the enemy to 'hurt' depending on whether self.has_been_hit_by_blast is True. From there the animation speed is increased, and that variable is set to True up until one loop of the animation is played, which then is set to false and the animation speed is reduced to the original

      Date: 11 / 11 / 2026:
            1) Removed the before fullscreen audio, as it interfered with the coherence of the game.
            2) 
                  Initial Issue: Loading assets taking time for the game to actually load, whilst the loading animation is an obsolete cutscene without any significance.

                  Fixes: Used Github's copilot as assistance to do the following:
                        i) Loading files / sound effects that are involved in the GAME itself, rather than the menu are dealt with the subroutines from support.py in all the relevant files and classes.
                        ii) Storing all the UI related / Non - Game assets in a dictionary in the support.py file
                        iii) Making a cache key for each necessary file path, aiding in efficient fetching of assets
                        iv) Automatic discovery of relevant game assets
                        v) Adding asset validation based on supported file extensions mentioned in support.py
                        vi) Organising asset loading responsibilities into diffirent subroutines, which is more convienient.
                        vii) Normalising file paths before caching to ensure that the cache keys are consistent.

      Date: 14 / 11 / 2026:
            1) Restricting movement and attack of player if in healing state --> The healing animation of the player uses the player's idle position, and so any movement / attack while healing looks weird. To solve this, a condition has been placed for both the attack and the movement that the player is not in the healing state.
            2) Finishing design of the sword button for the player [Close-Range attack] [Not yet implemented into the game]
            3) Limiting the enemy laughing sound effect to when the enemy is NOT attacking --> Improves the coherence of the game, and also makes it less annoying, more work is needed on the enemy laughing sound effect.
            4) Completing the animation of the player getting hurt and its Implementation --> Under the condition that the enemy is in the 'attack' state, and the two rects are colliding, a boolean variable 'self.is_player_damaged' is set to True, with which the animation is played ONCE, and then the variable is set to False.
            5) Ensuring that the health orb does not spawn at the same point or in the proximity of the player --> Since the spawn point of the health orb is randomised, it was very likely that the health orb would spawn at the same point as the player, and so the player is suddenly healed, an unfair cheat. To solve this, in the function 'health_orb_update_with_player', a condition has been placed based upon the spawn point of the health orb not being equal to the x coordinate of the player, or +- 200, in which the health orb will then spawn.
            6) Adding a smooth knockback effect on the player when the enemy is attacking the player. I first gave the enemy kicking some attributes, rather than something generalised in case when I add more attacks for the enemy, with which the knockback effect code is decided, which is similar to that for the enemy when it is collided against the blast. See [07/11/2026]
            7) Preventing any double damage that the enemy causes onto the player due to enemy attack, this was done by placing a condition that 'not self.is_player_damaged' is True.

      Date: 16 / 11 / 2026:
            1) Used PixelLab's Character Generator to create the sword attack animation of the player, for both east and west. Implementation into the player's attack system is yet to be done. [Animating characters is not my strong point]
            2) Limiting when the player can collect the health orb and heal based on the frame index of the health orb, this is to ensure that the necessary animation of the health orb is complete, before the player can heal from it.

      Date: 17 / 11 / 2026:
            1) Changing all previously present attack variables to relate to the blast attacks themselves, this was done as to seperate the processes of the blast attacks and the sword attacks, making the coding process much more convenient.
            2) The sword buttons have been put into the program and is displayed at the top right of the screen.
            3) Integretion of the player sword attack animation for both directions into the program, and what occured is as follows:
                  i) A problem that I encountered was that when the sword attack button (Z) was pressed, the animation would not play except if the enemy was in proximity of the player.
                  ii) Sword damage will be checked at the fourth frame, so when the two hitboxes are colliding and the sword attack animation is in its fourth frame, the damage onto the enemy will be registered.
                  iii) Files are now loaded in filename order, so that frame consistenly match numbered files.
                  iv) The blast and sword attacks use the same 'self.has_been_hit' flag in the Enemy class, which now resets whenever the hurt animation finishes, rather than dealing with them seperately.

      Date: 18 / 11 / 2026:
            1) Changing the animation speed for the sword attack from 0.15 to 0.25, this was done for the animation to be smoother, and to make the game more fast paced, which makes the player more engaged with the game.
            2) Limiting movement of player when in sword attack state --> The animation for the player in that case is based upon the idle position, and so for a more coherent look, no movement is allowed when the sword attacking animation is played.
            3) Used PixelLab's Character Generator for the animation of the enemy throwing the scythe for both directions, east and west.

      Date: 20 / 11 / 2026:
            1) Displaying the health gained by the player --> This was done by first generating the text, which just displays the health to be gained of the health orb, then we check whether if the variable player.has_player_collected_health_orb is True, by then the text is displayed for as long as the player is in the healing state, the current display of the text is simple and vanishes once the animation is done. More work could be done to make it look more smoother
            2) Changing point of collision between player and health orb --> Instead of using a rect style arguement for the collisions, which often times leads to the player getting healed eventhough they visibly do not meet. To fix this, I used a point style arguement by using .collidepoint(), which ensures that the player rect collides with the CENTRE of the health orb, causing a more accurate healing detection.s

      Date: 22 / 11 / 2026:
            1) Changing position limits for which health orb can spawn, so that the health orb is not too close to the player
            2) Completing the animation of the scythe projectile, which has 8 frames.
            3) Fixing the animation of the enemy scythe attack, making sure it is adequately sized.
            4) Sound Effects for both scythe, and the player getting hurt
            5) Fixing the animation of the enemy scythe attack, by removing the scythe from frames 9 to 11, which was on the enemy's hand, to improve the coherence of the animation.
            6) Implementing the enemy scythe attack, which is as follows:
                  i) Set and adjusted the enemy's notice, scythe, and kick radii.
                  ii) Set up the vectors used to determine the scythe's starting and target positions.
                  iii) Added a 50/50 chance for the enemy to enter the scythe attack or walk state when it is within the relevant radius.
                  iv) Updated the relevant vectors when the enemy enters the scythe attack state.
                  v) Added scythe movement progress, giving the projectile an arc-like trajectory.
                  vi) Added rendering for the scythe projectile.
                  vii) Added player damage registration for scythe collisions in the Player class.

      Date: 23 / 11 / 2026:
            1) Dispaying text of the damage that the player recieves, which stays for as long as the player is in the hurt state.
            2) Limiting movement of player when in the hurt state --> The relevant animation is built upon the idle state of the player.
            3) Smoothening the display of the hurt and healing texts of the player --> As for the fading effect, the set_aplha() function was used, with which the value inside the brackets change based upon the fade speed. As for the text going upwards, this was done by setting an offset based on the vertical axis, with which the y coordinate of the text is substracted by. This offset changes by its addition to (frame speed / 10). Both of these features combined gives a more aesthetic feel to the game, not overwhelming the player with blunt displays.
            4) Limiting animation speed to only when sprinting --> This was given its own if statement as before, various animations would not fully play if the player was running, such as the healing animation. Now all the animations will be fully played irregardless of the player running, or walking at normal speed.
            5) Improving animation of the scythe by adding the effect of air represented in white onto the relevant frames.
            6) Flipping the image of the scythe if the enemy is facing left, so that the animation on both directions remain consistent.
      
      Date: 25 / 11 / 2026:
            1) Randomising when the health orb spawns --> The random.choice function is used so that there is a 50/50 chance of the health orb spawning. This was done to increase the difficulty of the game such that the player does not have a confirmed chance of healing.
            2) Implementing a banana peel that causes the player to slip:
                  i) Setting up the banana peel's attributes.
                  ii) Loading the animation frames to display on screen.
                  iii) Dividing the animation into two parts: the active phase, during which the peel unfolds and lands on the ground, and the outro, during which it disappears. Collision is enabled during the active phase, except while the peel is unfolding. The outro plays after the player collides with the peel or its duration expires.
                  iv) Randomising the banana peel's spawn point, as with the health orb.
                  v) Giving the banana peel a 50/50 chance to spawn.
                  vi) Implementing the player's slip in player.py by increasing the player's velocity by the amount of slipping when triggered.
                  vii) Adding a whooshing/slipping sound effect when collision occurs.

      Date: 26 / 11 / 2026:
            1) Displaying text of damage registered on enemy --> This was done in a similar way as that for the player, except for the y_offset. This is because the text is not clear and goes towards the enemy health bar, making the game less coherent. The text is now displayed in a yellow colour, with the Hex Code '#dfce67'
            2) Implementation of a game over screen when the player dies, and this is as follows:
                  i) Setting the player to dead only when their health reaches zero and when the death aimation of the player is fully complete, and playing the player death sound effect.
                  ii) Displaying a dimmed arena with a "GAME OVER" message and playing the game-over sound effect.
                  iii) Showing the game-over screen for at least two seconds, or for the duration of the sound effect if it is longer.
                  iv) Returning to the existing main menu after the game-over screen, without creating a separate menu.
            3) Rendering the main menu to an off-screen surface before displaying it, preventing the exit button from briefly appearing before the rest of the menu.

            4) Randomising the spawn points of the droppable (either health orb or banana peel), which is as follows [with the help of Github Copilot]:
                  i) Selecting a random horizontal position within the screen boundaries.
                  ii) Keeping the item at least 200 pixels from the player's horizontal position whenever the screen has a suitable position.
                  iii) Choosing the available position farthest from the player if the screen is too narrow to meet the distance requirement.
                  iv) Using the same distance rule for both item types and when they spawn again.
            5) Randomising which of the droppables is to spawn, which is as follows:
                  i) Choosing the item type randomly each time a new droppable is due to spawn, instead of fixing the type for the whole game. This could lead to an increase in spontaneity for the player, making the game more interesting.
                  ii) Spawning only one item type at a time, rather than showing the health orb and banana peel together, so the two effects cannot overlap. The screen will be less cluttered, and so less overwhelming for the player.
                  iii) Limiting when the health orb should spawn based upon the health of the player and a 50/50 chance via the random/choice() function, where if any of these conditions are False, the banana peel is given more priority.
                  iv) Selecting the next item only after the health orb is collected or expires, or after the banana peel finishes its animation. This reduces unnecessary CPU usage, which should make the game run faster, or reduce lagging.
                  v) Repeating the selection process for each new drop, so the item type can change from one spawn to the next. This reduces any repeats in the type of droppable that is spawned.
                  vi) Applying the same health-based decision and one-item-at-a-time rule throughout subsequent droppable cycles.

      Date: 27 / 11 / 2026:
            1) Limiting sword attack to when the direction in which both the enemy and the player are facing is not the same. 
            2) Stopping all forms of attack on the enemy once hit
            3) Completing animation and its implementation of the enemy dying
            4) Implementation of a new level screen once the enemy dies, which is as follows:
                  i) Adding a dark overlay on the screen, and displaying the relevant text, and playing the sound effect.
                  ii) Keeping that screen on for a set duration of time.
                  iii) Progressing into a new level with updated stats for both player and enemy --> More work is needed in this regard.
            5) Fixing enemy kick flicker and player control during damage: [GLITCH AFFECING GAMEPLAY]
                  i) Matching the enemy's initial sprite and hitbox sizing to its 200x200 animation frames, preventing the enemy from shifting position when its first animation frame is drawn.
                  ii) Keeping the enemy's kick state and facing direction through the kick's contact frames, so crossing the attack-radius boundary no longer resets the animation before the hit can register.
                  iii) Defining the kick contact window once as frames 5-6 and using that range for player damage detection, keeping damage aligned with the visible kick animation.
                  iv) Allowing the player to move while the hurt animation plays, while retaining the hurt animation and damage immunity that prevents repeated hits during the same hurt sequence.
            6) Fixing glitch of blast attack damage not being registered on enemy --> Initially, if the blast were to collide the enemy whilst the enemy was moving, no damage would be given. To fix this, the point of collision was made to be more specific, the centre of the hitbox of the enemy.

      Date: 28 / 11 / 2026:
            1) Creating an exp system for the player if any of their attacks succesfuly damaged the enemy. This is to be used in a shop between new levels where the player can upgrade their stats.
            2) Using a sound effect instead of text if the player may press on certain things that are not available --> Will be most helpful for the shop.
      
      Date: 29 / 11 / 2026:
            1) Implementation of the shop which is as follows:
                  i) Giving each relevant stat of the player a price based in EXP.
                  ii) Drawing the shop menu, and scaling it based on the relevant dimensions of the screen.
                  iii) Displaying all the relevant information onto the menu using Pygame.Rect, and converting the information into string. --> [With Help from Copilot]
                  iii) Ensuring that the font size with which information is displayed is appropriate, and if its size is bigger than the relevant rectangle for each information, the font size will be readjusted.
                  iv) Making a basic if-else loop where upgrades will happen if the player has adequate exp, and if not a sound effect is played to show that the transaction has failed.
                  v) Ensuring that for every new level, the stats of the player is changed, and then updated.
                  vi) 50/50 chance of the shop spawning.
            2) Ensuring there are no key errors that occur in the player's self.status by considering the replacement of the sword_attack with the other actions when necessary. [A glitch that would crash the game]
            3) Generating loading screen messages and keeping their centres alligned for a better look
      
      Date: 30 / 11 / 2026:
            1) Changing the controls of the player attack: 
                  i) Removing the need of the Q button.
                  ii) Blue Blast button is now assigned to K.
                  iii) Purple Blast button is now assigned to L. 
                  iv)  Sword button is now assigned to J.
                  v) Changed the relevant button drawings.
            2) Allowing the player to set a username for themself: [To be distinct from the enemy]
                  i) Coded a subroutine to handle the username of the player.
                  ii) Adding the relevant instructions (and rectangles where the input occurs) onto the screen. 
                  iii) Programmed a basic loop based upon player input for adding and removing text, and even considering if the player decides not to type anything for their username
                  iv) Displaying the username which is inside a rectangular box at its proper coordinates in the game at player.py

      Date: 15 / 12 / 2026:
            1) Changed some of the fonts, and their respective sizes and their applications to improve the UI of the game, making everything more proper.
            2) Removed unnecessary files

      Date: 18 / 12 / 2026:
            1) Completed animation of the special sword attack of the player, with some refinments to make the animation more smoother, implementation is yet to be done.
            2) Designed a button that the player has to press for the special attack to occur