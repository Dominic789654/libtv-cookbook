# Case 03 — Grid storyboard + cross-shot consistency

- **Status:** `source-based`
- **Sources:** AIHub LibTV page <https://www.aihub.cn/tools/libtv>; Baidu Cloud workflow article <https://cloud.baidu.com/article/10150628>
- **Reported features:** slash-menu 9/25-grid storyboards, character/scene assets, batch keyframes → video

## Reconstructed graph

```
Script
  └─ Image (9-grid exploration)
       ├─ chosen cell → Image (full-size keyframe, character ref attached)
       │                  └─ Video
       └─ 25-grid pass for continuity (optional)
                          └─ more keyframes → Video
```

## Decisions worth copying

1. **Explore in grids, deliver in singles.** A grid is a contact sheet; final frames are regenerated at full size.
2. **Character asset upstream.** The grid is only useful if every cell references the same character; otherwise it produces nine different people.
3. **Two-stage grid.** 9-grid for angle selection, 25-grid when a sequence needs more continuity.
4. **Batch after approval.** Generate keyframes in a batch, approve, then animate; do not animate the grid.
5. **Text in the editor.** Labels and captions are added after generation; models still warp small text.

## Failure modes reported or implied

- Grid cells look better than full-size regenerations (detail is invented at higher resolution).
- Character drifts when the reference is attached only to the first cell.
- Batch generation burns credits before a human approves anything.

## If you reproduce it

Record which grid option you used, how many cells survived full-size regeneration, and the cost per approved frame. That number is the real value of the recipe.
