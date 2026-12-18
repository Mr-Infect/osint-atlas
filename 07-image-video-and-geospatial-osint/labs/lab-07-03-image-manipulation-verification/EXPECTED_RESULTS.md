# Expected Results — LAB-07-03

- `social_reupload_q80.jpg` exhibits low mean absolute luma residual against `original_scene.png` (`<= 6.0` on 0..255 scale) and tight `pHash` distance (`<= 4`).
- `modified_splice.jpg` triggers localized high pixel error (`max_region_delta >= 100`) and higher histogram shift, logged with an uncertainty disclaimer noting authentic comparison requires verified baseline `original_scene.png`.
