"""Build the portable skill-only ZIP, with no network access or third-party packages."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("ai-engineering-tutor","general-learning-tutor","indengpt","math-tutor",
           "programming-tutor","research-coach","statistics-tutor")
GUIDE = """Tutor Skills 0.3.0

Choose one folder under skills/ and copy the entire folder to a skill location
supported by your assistant. Keep LICENSE and any references with SKILL.md.
For example, math-tutor/SKILL.md and math-tutor/LICENSE must stay together.
You can also read the instructions without installing anything.

The full repository contains the optional Python practice reader and test suite:
https://github.com/Matt-xyl/tutor-skills/tree/v0.3.0
"""


def entries():
    result={"INSTALL.txt":GUIDE.encode("utf-8")}
    for folder in FOLDERS:
        root=ROOT/"skills"/folder
        selected=[root/"LICENSE",root/"SKILL.md"]
        if (root/"references").is_dir():
            selected.extend(sorted((root/"references").glob("*.md")))
        for p in selected:
            if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(ROOT/"skills"):
                raise ValueError("Missing or redirected skill file: "+p.name)
            result[p.relative_to(ROOT).as_posix()]=p.read_bytes().replace(b"\r\n",b"\n")
    return result


def write_zip(target):
    with ZipFile(target,"x") as z:
        for name,data in sorted(entries().items()):
            info=ZipInfo(name,date_time=(2026,12,11,0,0,0))
            info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=9)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path,help="New ZIP path; an existing file is never overwritten.")
    args=parser.parse_args()
    try:
        write_zip(args.output)
    except FileExistsError:
        parser.error("Output already exists. Choose a new path.")
    print(args.output)
