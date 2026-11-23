# module · what `voxel.bat` reads besides the code

Everything here is plain text or JSON. You rarely edit it by hand: the menu (**S**, settings) writes it. Delete a file to
make the program forget it.

| File | What | Git |
|---|---|---|
| `header.txt` | the ASCII header drawn at the top of the menu (any text, up to about 90 columns; the colour gradient is added by the program). Replace the art freely | tracked |
| `settings.json` | every variable you set: paths (`paths.animals`, `paths.blender`, `paths.export`), the export copy (`collect.layout`, `collect.overwrite`, `collect.after_package`, `collect.open`), render (`render.jobs`, `render.confirm`), look (`ui.color`, `ui.header`, `ui.splash`, `ui.keys`, `ui.pause`) and the rebound keys (`hotkey.<action>`) | this PC's, ignored |
| `options.json` | the checkboxes of each job, remembered so the next run starts where you left off | this PC's, ignored |
| `python_path.txt` | this PC's `python.exe` with Pillow, openpyxl and PyMuPDF (the launcher reads it before Python can run; also set from S > Paths) | this PC's, ignored |
| `blender_path.txt` | an older way to name `blender.exe`; the setting `paths.blender` wins over it | this PC's, ignored |

Command line: `voxel.bat set` lists every setting with its value, `voxel.bat set paths.export D:\Exports` changes one,
`voxel.bat set paths.export -` returns it to the default, `voxel.bat get paths.export` prints one.
