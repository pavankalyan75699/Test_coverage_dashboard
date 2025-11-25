
import xml.etree.ElementTree as ET
from collections import defaultdict
from dataclasses import dataclass, field
from typing import List


@dataclass
class FileCoverage:
    file: str
    coverage: float
    total: int
    covered: int
    missed_lines: List[int] = field(default_factory=list)


def parse_coverage_xml(filename: str) -> List[FileCoverage]:
    """
    Parse coverage.xml produced by coverage.py and return
    per-file coverage info including missed line numbers.
    """
    tree = ET.parse(filename)
    root = tree.getroot()

    files = defaultdict(lambda: {"total": 0, "covered": 0, "missed": []})

    # coverage.py structure: <class filename="..."><lines><line .../></lines></class>
    for cls in root.iter("class"):
        filename = cls.get("filename")
        if not filename:
            continue

        file_entry = files[filename]

        lines_elem = cls.find("lines")
        if lines_elem is None:
            continue

        for line in lines_elem.findall("line"):
            num = int(line.get("number", "0"))
            hits = int(line.get("hits", "0"))

            file_entry["total"] += 1
            if hits > 0:
                file_entry["covered"] += 1
            else:
                file_entry["missed"].append(num)

    result: List[FileCoverage] = []
    for filename, info in files.items():
        total = info["total"]
        covered = info["covered"]
        coverage = (covered / total * 100) if total > 0 else 0.0
        result.append(
            FileCoverage(
                file=filename,
                coverage=coverage,
                total=total,
                covered=covered,
                missed_lines=sorted(info["missed"]),
            )
        )

    return result
