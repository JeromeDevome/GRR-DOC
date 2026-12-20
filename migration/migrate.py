
from pathlib import Path
import re
import shutil
import unicodedata
import json

SOURCE = Path("/var/www/html/GRR/DOC2/user/pages")
OUTPUT = Path("/var/www/html/GRR/DOC/migration/output")
DOCS = OUTPUT / "docs"
STATIC = OUTPUT / "static/grr-doc-assets"
VERSIONS = OUTPUT / "versions"

def slug(name):
    name = re.sub(r"^\d+\.", "", name)
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = name.lower().replace(" ", "-")
    name = re.sub(r"[^a-z0-9._-]", "-", name)
    return name

def notice_conversion(content):
    result = []
    fence = None

    for line in content.splitlines():
        stripped = line.strip()

        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            result.append(line)
            continue

        if fence is None:
            match = re.match(r"^(!{1,4})\s+(.+)$", line)

            if match:
                count = len(match.group(1))
                text = match.group(2)

                kind = {
                    1: "warning",
                    2: "warning",
                    3: "note",
                    4: "tip"
                }[count]

                result.extend([
                    f":::{kind}",
                    text,
                    ":::"
                ])
                continue

        result.append(line)

    return "\n".join(result) + "\n"

def main():
    if OUTPUT.exists():
        raise SystemExit(
            "Le dossier output existe déjà. Renomme-le ou supprime-le après vérification."
        )

    DOCS.mkdir(parents=True)
    STATIC.mkdir(parents=True)
    VERSIONS.mkdir(parents=True)

    pages = list(SOURCE.rglob("default.md"))
    variants = list(SOURCE.rglob("default.*.md"))

    print(f"Pages principales trouvées : {len(pages)}")
    print(f"Versions alternatives : {len(variants)}")

    for source in pages:
        relative = source.parent.relative_to(SOURCE)

        destination_dir = DOCS.joinpath(
            *[slug(part) for part in relative.parts]
        )
        destination_dir.mkdir(parents=True, exist_ok=True)

        content = source.read_text(encoding="utf-8")

        # Extraction du titre Grav
        match = re.match(
            r"\A---\s*\n(.*?)\n---\s*\n?",
            content,
            re.DOTALL
        )

        title = None

        if match:
            title_match = re.search(
                r"^title:\s*['\"]?(.*?)['\"]?\s*$",
                match.group(1),
                re.MULTILINE
            )

            if title_match:
                title = title_match.group(1)

            content = content[match.end():]

        if not title:
            title = relative.parts[-1] if relative.parts else "Accueil"

        # Conversion des liens vers les ressources locales
        def convert_link(match):
            target = match.group(2)
            if re.match(r"^(https?:|mailto:|/|#)", target):
                return match.group(0)

            clean_target = target.split("#")[0].split("?")[0]
            asset = (source.parent / clean_target).resolve()

            if not asset.is_file():
                return match.group(0)

            try:
                rel_asset = asset.relative_to(SOURCE.resolve())
            except ValueError:
                return match.group(0)

            asset_path = STATIC.joinpath(
                *[slug(part) for part in rel_asset.parts]
            )
            asset_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(asset, asset_path)

            public_path = "/grr-doc-assets/" + "/".join(
                [slug(part) for part in rel_asset.parts]
            )

            suffix = target[len(clean_target):]
            return match.group(1) + public_path + suffix + match.group(3)

        content = re.sub(
            r"(!?\[[^\]]*\]\()([^)]+)(\))",
            convert_link,
            content
        )

        content = notice_conversion(content)

        output_file = destination_dir / "index.md"

        output_file.write_text(
            "---\ntitle: " + json.dumps(title, ensure_ascii=False) +
            "\n---\n\n" + content,
            encoding="utf-8"
        )

        print("OK :", output_file.relative_to(OUTPUT))

    # Conservation des versions historiques sans les publier
    for source in variants:
        relative = source.relative_to(SOURCE)
        destination = VERSIONS / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    # Copie des autres ressources : images, fichiers Excel, PDF...
    for source in SOURCE.rglob("*"):
        if not source.is_file():
            continue

        if source.suffix.lower() == ".md":
            continue

        relative = source.relative_to(SOURCE)
        destination = STATIC.joinpath(
            *[slug(part) for part in relative.parts]
        )
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    print("\nMigration terminée.")
    print("Documents :", DOCS)
    print("Ressources :", STATIC)
    print("Versions archivées :", VERSIONS)

if __name__ == "__main__":
    main()

from pathlib import Path
import re
import shutil
import unicodedata
import json

SOURCE = Path("/var/www/html/GRR/DOC2/user/pages")
OUTPUT = Path("/var/www/html/GRR/DOC/migration/output")
DOCS = OUTPUT / "docs"
STATIC = OUTPUT / "static/grr-doc-assets"
VERSIONS = OUTPUT / "versions"

def slug(name):
    name = re.sub(r"^\d+\.", "", name)
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = name.lower().replace(" ", "-")
    name = re.sub(r"[^a-z0-9._-]", "-", name)
    return name

def notice_conversion(content):
    result = []
    fence = None

    for line in content.splitlines():
        stripped = line.strip()

        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            result.append(line)
            continue

        if fence is None:
            match = re.match(r"^(!{1,4})\s+(.+)$", line)

            if match:
                count = len(match.group(1))
                text = match.group(2)

                kind = {
                    1: "warning",
                    2: "warning",
                    3: "note",
                    4: "tip"
                }[count]

                result.extend([
                    f":::{kind}",
                    text,
                    ":::"
                ])
                continue

        result.append(line)

    return "\n".join(result) + "\n"

def main():
    if OUTPUT.exists():
        raise SystemExit(
            "Le dossier output existe déjà. Renomme-le ou supprime-le après vérification."
        )

    DOCS.mkdir(parents=True)
    STATIC.mkdir(parents=True)
    VERSIONS.mkdir(parents=True)

    pages = list(SOURCE.rglob("default.md"))
    variants = list(SOURCE.rglob("default.*.md"))

    print(f"Pages principales trouvées : {len(pages)}")
    print(f"Versions alternatives : {len(variants)}")

    for source in pages:
        relative = source.parent.relative_to(SOURCE)

        destination_dir = DOCS.joinpath(
            *[slug(part) for part in relative.parts]
        )
        destination_dir.mkdir(parents=True, exist_ok=True)

        content = source.read_text(encoding="utf-8")

        # Extraction du titre Grav
        match = re.match(
            r"\A---\s*\n(.*?)\n---\s*\n?",
            content,
            re.DOTALL
        )

        title = None

        if match:
            title_match = re.search(
                r"^title:\s*['\"]?(.*?)['\"]?\s*$",
                match.group(1),
                re.MULTILINE
            )

            if title_match:
                title = title_match.group(1)

            content = content[match.end():]

        if not title:
            title = relative.parts[-1] if relative.parts else "Accueil"

        # Conversion des liens vers les ressources locales
        def convert_link(match):
            target = match.group(2)
            if re.match(r"^(https?:|mailto:|/|#)", target):
                return match.group(0)

            clean_target = target.split("#")[0].split("?")[0]
            asset = (source.parent / clean_target).resolve()

            if not asset.is_file():
                return match.group(0)

            try:
                rel_asset = asset.relative_to(SOURCE.resolve())
            except ValueError:
                return match.group(0)

            asset_path = STATIC.joinpath(
                *[slug(part) for part in rel_asset.parts]
            )
            asset_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(asset, asset_path)

            public_path = "/grr-doc-assets/" + "/".join(
                [slug(part) for part in rel_asset.parts]
            )

            suffix = target[len(clean_target):]
            return match.group(1) + public_path + suffix + match.group(3)

        content = re.sub(
            r"(!?\[[^\]]*\]\()([^)]+)(\))",
            convert_link,
            content
        )

        content = notice_conversion(content)

        output_file = destination_dir / "index.md"

        output_file.write_text(
            "---\ntitle: " + json.dumps(title, ensure_ascii=False) +
            "\n---\n\n" + content,
            encoding="utf-8"
        )

        print("OK :", output_file.relative_to(OUTPUT))

    # Conservation des versions historiques sans les publier
    for source in variants:
        relative = source.relative_to(SOURCE)
        destination = VERSIONS / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    # Copie des autres ressources : images, fichiers Excel, PDF...
    for source in SOURCE.rglob("*"):
        if not source.is_file():
            continue

        if source.suffix.lower() == ".md":
            continue

        relative = source.relative_to(SOURCE)
        destination = STATIC.joinpath(
            *[slug(part) for part in relative.parts]
        )
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    print("\nMigration terminée.")
    print("Documents :", DOCS)
    print("Ressources :", STATIC)
    print("Versions archivées :", VERSIONS)

if __name__ == "__main__":
    main()
