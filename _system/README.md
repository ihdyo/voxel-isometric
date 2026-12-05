# _system · engine, data, logs

| Path | What |
|---|---|
| `studio/blender/vf_standards.py` | every number of the look (camera, voxel, bevel, light rigs, plastic, shadow, profiles, sizes, framing, the information layouts, IDs), each marked NILANT / ADAPTED / NEW with its reason |
| `studio/blender/vf_voxel.py` | the voxel grid an animal's `model.py` writes (plain Python) and its checks |
| `studio/blender/vf_scene.py` | the Blender side: meshes, stage, six composition scenes and cameras, profiles, the two passes and the composite |
| `studio/blender/vf_job.py` | one background Blender run (written as a job file by `vf.py`) |
| `studio/blender/selftest_model.py` | the placeholder creature of `vf.py selftest` |
| `studio/scripts/vf.py` | the command line (see `CLAUDE.md → Commands`) |
| `studio/scripts/vflib.py` | paths, palette maths, Blender runner, IDs, the standards fingerprint |
| `studio/scripts/infographic.py` | the information artwork composer (Pillow) |
| `studio/scripts/registry.py` | the registry workbook and the platform workbooks (Adobe Stock, Shutterstock, Gumroad) |
| `studio/scripts/stock.py` | the stock JPEG, the per-item upload CSVs and the platform CSV formats (`CSV_FORMATS`) |
| `studio/scripts/publish.py` | volumes (100 items of a category): the stock CSVs, the Gumroad zips by version and the listing |
| `../_for human_/module/` | this PC's settings (`blender.exe`, the voxels folder, the export folder), remembered choices and the ASCII header: set from `voxel.bat` > S |
| `data/standards.lock.json` | fingerprint of the approved engine (`vf.py lock`, checked by `vf.py verify`) |
| `data/categories.json` | the categories (fauna, flora, ...): folder, collection, volume size, stock categories, keywords |
| `data/gumroad.json` | the Gumroad versions (Basic, Plus, Pro) and their prices |
| `data/brand.json` | the library's names and the owner's publishing identity |
| `log/` | `WORKLOG.md` (what happened), `DECISIONS.md` (what was decided, newest wins), `PLAN.md` (what is open) |
| `cache/` | previews, information plates, selftest renders, Blender job logs; safe to delete, git-ignored |
