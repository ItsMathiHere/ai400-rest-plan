"""CSV / Excel import into SQLite (§6).

Reads one CSV per dataset from `backend/data/`, or one sheet per dataset from an
uploaded workbook, validates each frame, persists accepted rows and returns an
ImportReport so data issues are visible during the demo.

TODO: implement read_frames_from_dir(), read_frames_from_workbook() and
import_frames(). Load `players` first so later datasets can be reference-checked.
"""
