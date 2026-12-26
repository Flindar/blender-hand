# blender-hand

A realistic hand closed around a handle, built from Python in Blender. Finger joints of different length, knuckles, tendons, veins, skin folds, nails and uneven skin colour. No downloaded model.

![The hand from four sides](example.jpg)

## Try it

```
blender -b -P example.py
```

It saves `hand.blend` next to the script. Tested with Blender 5.3.1 on Windows.

## Use it in your scene

```python
start(); materials(skin=(.34, .155, .085))
grip = empty('Grip')              # the handle runs along the Z axis of this empty
hand(grip, side=1)                # side=-1 for the other hand
hand(grip, side=1, size=(.8, .9, 1), cuff=False)
```

Move and rotate `grip` and the hand goes with it. It is a fixed grip for a handle about 4 to 5 cm thick when 1 unit is 1 m. The fingers are not rigged.

## What helped me get it right

Photos worked better than words. Give your agent two or three pictures of a hand holding the same kind of object and ask it to compare the thumb, the knuckles and the nails with its own render.

## The set

Start here: [character-starter](https://github.com/Flindar/character-starter), a simple viking and a plague doctor, one command to a finished video

1. [blender-shapes](https://github.com/Flindar/blender-shapes): build a detailed object from Python
2. [blender-hand](https://github.com/Flindar/blender-hand): a realistic hand that holds something
3. [impact-fx](https://github.com/Flindar/impact-fx): ice, shockwave, sparks and lightning
4. [mouse-orbit](https://github.com/Flindar/mouse-orbit): turn any model like a person with a mouse
5. [parallel-render](https://github.com/Flindar/parallel-render): render with several Blender processes, stop and resume
6. [studio-hud](https://github.com/Flindar/studio-hud): put it inside a 3D editor panel
7. [hit-sounds](https://github.com/Flindar/hit-sounds): make the sound
8. [html-to-mp4](https://github.com/Flindar/html-to-mp4): turn the page into a video

This is a cleaned up, simplified version of the code behind the character videos on [@8Flindar8](https://x.com/8Flindar8). It was written with Claude. The full characters from the videos are not included.

MIT license.
