# Print Set Size

Which matching frames can you buy for two images with different resolutions? This small Python command finds the largest **whole-inch** size that every image can fill at a chosen aspect ratio and pixel density, without upscaling.

It runs offline with Python 3.8+ and the standard library. It reads pixel dimensions only. No artwork files are needed.

## Try a pair of prints

```sh
python3 print_set_size.py 4800x7200 3600x5400 --ppi 300 --ratio 2:3
```

```text
Largest shared size: 12 x 18 in at 300 PPI
Required after cropping: 3600 x 5400 px
Image 1 estimated crop: 0.0% of area
Image 2 estimated crop: 0.0% of area
```

The first image alone supports 16 × 24 inches. The second limits the pair to 12 × 18. Swap the second image for a landscape print by entering `5400x3600`. The result stays the same because you can turn the frame.

## Why rounding matters

The defaults are 300 pixels per inch (PPI) and a 2:3 ratio. At this ratio, each whole-inch size is a multiple of 2 × 3 inches. Each step needs 600 × 900 pixels at 300 PPI.

For each image, divide its shorter and longer edges by the corresponding pixel requirements. Round both down and keep the smallest result across all images. A file measuring **3599 × 5400** falls one pixel short of the sixth step. The largest exact 2:3 option with whole-inch edges is then **10 × 15 inches**. Fractional sizes may fit between steps.

## Check the crop

```sh
python3 print_set_size.py 4800x2400 --ratio 1:1 --ppi 240
```

A 10 × 10 inch print fits. Filling a square with this image discards half the original area. The estimate measures cropping alone and rounds to one decimal place. Check where the crop falls before printing.

- Enter one or more images. Each number must be a positive integer of up to nine digits. Equivalent ratios such as 4:6 and 2:3 produce the same result.
- The calculation assumes edge-to-edge coverage with a freely positioned crop. It does not account for extra bleed, printer margins, stock frame sizes or image sharpness.
- Exit codes are `0` for a result, `1` if no whole-inch size fits and `2` for invalid arguments.

Run the checks with `python3 -B -m unittest -v`.

## Related tools

I also built the [free RatioHarbor print size calculator](https://ratioharbor.elated-dog-3643.chatgpt.site/print-size-calculator?utm_source=github) for comparing common paper sizes and checking alternatives with white margins. I’m developing a separate Mac app to crop and package sets for buyers. The app is still in testing and is not for sale.

Already have small photos? The [free 4×6 photo layout tool](https://ratioharbor.elated-dog-3643.chatgpt.site/4x6-photo-layout?utm_source=github&utm_campaign=sheets) arranges up to four 2×3 prints on one 1200 × 1800 JPEG. Photos stay in your browser. Use the sheet calculator before printing a batch. For 13 prints, zero gap and zero margin use four sheets. A 0.1-inch gap cuts capacity to two prints per sheet, so the same batch needs seven. [Watch the 24-second example](https://www.youtube.com/shorts/H5bvvXxOsqc).

For a matching set, name the files `Coast_01.jpg` and `Coast_02.jpg`. The [free two-frame mockup](https://ratioharbor.elated-dog-3643.chatgpt.site/pair-wall-art-mockup?utm_source=github&utm_campaign=studio) puts `01` on the left even when selected second. It also checks up to 120 filenames for missing or duplicate numbers. The room illustrates placement. Use the calculator above for print dimensions.
