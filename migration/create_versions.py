from pathlib import Path
import shutil
import json

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "migration/output/docs"
ARCHIVES = ROOT / "migration/output/versions"
DEST = ROOT / "versioned_docs"

VERSIONS = {
    "4.3": "4-3",
    "4.4": "4-4",
    "4.5": "4-5",
}

# Sauvegarde des versions précédentes
if DEST.exists():
    shutil.move(str(DEST), str(ROOT / "versioned_docs_backup"))

DEST.mkdir(parents=True, exist_ok=True)

for version, suffix in VERSIONS.items():

    target = DEST / f"version-{version}"

    if target.exists():
        shutil.rmtree(target)

    shutil.copytree(BASE, target)

    count = 0

    for historical in ARCHIVES.rglob(f"default.{suffix}.md"):

        relative = historical.relative_to(ARCHIVES)

        # Retrouver la page principale correspondante
        original_name = historical.name.replace(
            f".{suffix}.md", ".md"
        )

        destination = target / relative.parent / "index.md"

        if not destination.exists():
            print(f"PAGE NON TROUVEE : {destination}")
            continue

        shutil.copy2(historical, destination)
        count += 1

    print(f"GRR {version}: {count} pages historiques intégrées")

# Génération du fichier versions.json
versions_json = ROOT / "versions.json"

versions_json.write_text(
    json.dumps(
        ["4.5", "4.4", "4.3"],
        indent=2
    ) + "\n",
    encoding="utf-8"
)

print("Versions Docusaurus générées.")
