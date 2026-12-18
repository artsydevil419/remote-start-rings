# Remote Start Rings

Tactile frames to stick around the Remote Start button on an LG washer and dryer, so the button is easy to find by touch. Cut them on a Cricut or another cutting machine.

## What's here

- `heart-and-star.svg`: the cut file. It has a heart and a star. Each is one solid piece with a rectangular hole in the middle that fits around a button 1 inch wide by 1/2 inch tall, with 1 mm to spare on each side.
  - Heart: about 61 by 55 mm (2.4 by 2.2 inches).
  - Star: about 63 by 60 mm (2.5 by 2.4 inches).
  - The whole sheet is about 148 by 76 mm.
  - Put one shape on each machine so you can tell them apart by touch.
- `heart.png` and `star.png`: the same shapes as pictures, for phone versions of Design Space that only offer "Upload from photos". Black shape on white. After uploading, set the size by hand:
  - Heart: 2.41 inches wide (61.2 mm).
  - Star: 2.49 inches wide (63.3 mm).
- `make_png.py`: makes the PNGs from the SVG.
- `make.py`: makes the SVG. Change the button size, gap, or frame thickness at the top, then run `python make.py` (needs `pip install shapely`).

## Cutting with Cricut Design Space

1. Choose Upload, then Upload Image, and pick `heart-and-star.svg`. Save it as a cut image.
2. After you insert it, check that it's about 148 mm wide. If it isn't, set the width to 148 mm with proportions locked.
3. Choose Make It.

## Material

- Adhesive craft foam about 2 mm thick is the easiest to feel.
- Two or three stacked layers of permanent vinyl also work.
- Wipe the control panel with rubbing alcohol before sticking the frame on.

## Phone app with only "Upload from photos"

1. Open `heart.png` (or `star.png`) on GitHub on the phone, long-press the picture, and save or download it so it shows up in Photos.
2. In Design Space, tap Upload, then Upload from photos, and pick it.
3. Remove the white background, and also tap the white rectangle inside the shape so it becomes a hole.
4. Save it as a cut image, add it to the canvas, and set the width with the lock on (heart 2.41 in, star 2.49 in).
